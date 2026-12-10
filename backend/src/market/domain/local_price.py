"""Precio estimado en Jaén a partir de la bolsa (HU12).

Las cooperativas fijan su precio a partir de la bolsa. El equipo pregunta «¿a cuánto está el
quintal ahora?» y lo anota junto con el precio de la bolsa de ese momento: la relación entre
ambos (porcentaje) permite estimar, en vivo, cuánto se paga en Jaén mientras la bolsa se mueve.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from decimal import Decimal
from enum import StrEnum
from statistics import median

from market.domain.errors import InvalidLocalPriceError
from market.domain.quintal_price import TWO_DECIMALS

DEFAULT_WINDOW = timedelta(days=30)
MIN_RATIO = Decimal("0.40")  # por debajo, casi seguro es un error al escribir el precio
# Hasta 140 %: el mercado de Jaén puede pagar por encima del equivalente de la bolsa
# (entrevista del 13/11/2026: S/ 1 130 frente a S/ 967,27, el 116,8 %)
MAX_RATIO = Decimal("1.40")
FEW_OBSERVATIONS = 3  # con menos, la app avisa que el estimado tiene pocos datos
SYNTHETIC_MARK = "sintético"  # marca de los precios de demostración


MIN_YIELD = Decimal("50")  # rendimiento (%) razonable del pergamino; fuera, error al escribir
MAX_YIELD = Decimal("95")


class Quality(StrEnum):
    """Calidad con que los compradores de Jaén clasifican el pergamino («bueno, regular,
    corriente»). El estimado usa la calidad regular, que es la condición de referencia."""

    GOOD = "bueno"
    REGULAR = "regular"
    COMMON = "corriente"


class CoffeeType(StrEnum):
    """Tipos de café que el caficultor puede filtrar (cada uno con su propio porcentaje)."""

    CONVENTIONAL = "convencional"
    ORGANIC = "organico"  # orgánico / comercio justo
    SPECIALTY = "especial"


@dataclass(frozen=True)
class LocalPriceObservation:
    """Precio que pagaba una cooperativa y el precio de la bolsa en ese mismo momento."""

    observed_at: datetime
    cooperative: str
    coffee_type: CoffeeType
    paid_soles: Decimal  # S/ por quintal que paga la cooperativa al productor
    exchange_soles: Decimal  # precio de la bolsa en S/ por quintal en ese momento
    id: int | None = None  # lo asigna la base de datos; sirve para corregir o borrar
    quality: Quality | None = None  # None: precio anotado antes de registrar la calidad
    yield_pct: Decimal | None = None  # rendimiento (%) que informó el comprador, si lo dio

    def __post_init__(self) -> None:
        if not self.cooperative.strip():
            raise InvalidLocalPriceError("Escribe el nombre de la cooperativa")
        if self.paid_soles <= 0 or self.exchange_soles <= 0:
            raise InvalidLocalPriceError("El precio debe ser mayor a cero")
        if not MIN_RATIO <= self.ratio <= MAX_RATIO:
            raise InvalidLocalPriceError(
                f"El precio equivale al {self.ratio * 100:.0f} % de la bolsa: "
                "revisa si está bien escrito"
            )
        if self.yield_pct is not None and not MIN_YIELD <= self.yield_pct <= MAX_YIELD:
            raise InvalidLocalPriceError(
                f"El rendimiento debe estar entre {MIN_YIELD} % y {MAX_YIELD} %"
            )

    @property
    def is_reference(self) -> bool:
        """Calidad regular (o sin registrar): la que se usa para el estimado en Jaén."""
        return self.quality in (None, Quality.REGULAR)

    @property
    def ratio(self) -> Decimal:
        return self.paid_soles / self.exchange_soles


@dataclass(frozen=True)
class LocalEstimate:
    """Precio estimado en Jaén para un tipo de café, con los datos que lo respaldan."""

    coffee_type: CoffeeType
    ratio: Decimal
    estimated_soles: Decimal
    observations: int
    first_day: date
    last_day: date
    synthetic: int = 0  # cuántos de esos precios son sintéticos (demostración)

    @property
    def few_data(self) -> bool:
        return self.observations < FEW_OBSERVATIONS


class LocalPriceEstimator:
    """Estimado = precio de la bolsa × mediana de los porcentajes de los últimos 30 días."""

    def __init__(self, window: timedelta = DEFAULT_WINDOW) -> None:
        self.window = window

    def estimate(
        self, exchange_soles: Decimal, observations: Sequence[LocalPriceObservation]
    ) -> list[LocalEstimate]:
        estimates = []
        for coffee_type in CoffeeType:
            # Solo la calidad de referencia: mezclar «bueno» y «corriente» movería el estimado
            own = [o for o in observations if o.coffee_type is coffee_type and o.is_reference]
            if not own:
                continue  # sin precios anotados para ese tipo no se inventa un estimado
            # La mediana no se deja llevar por un precio raro cuando hay pocos datos
            ratio = Decimal(median(o.ratio for o in own))
            days = sorted(o.observed_at.date() for o in own)
            synthetic = sum(1 for o in own if is_synthetic(o.cooperative))
            estimates.append(
                LocalEstimate(
                    coffee_type,
                    ratio.quantize(Decimal("0.0001")),  # se redondea solo para mostrarlo
                    (exchange_soles * ratio).quantize(TWO_DECIMALS),
                    len(own),
                    days[0],
                    days[-1],
                    synthetic,
                )
            )
        return estimates


def is_synthetic(cooperative: str) -> bool:
    """Las cooperativas de demostración llevan «sintético» en el nombre (synthetic_data.py)."""
    return SYNTHETIC_MARK in cooperative.lower()

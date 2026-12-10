"""Precios SINTÉTICOS de cooperativas para la demostración (nunca para el experimento).

Solo se inventa lo que pagan las cooperativas: el precio de la bolsa de cada día es el real
(con el tipo de cambio de ese día). Se usan los nombres de compradores de Jaén con «(sintético)»
al final, para que nadie tome esos montos como lo que pagó la empresa, y el equipo los carga o
los borra desde «Equipo → Cooperativas».
"""

import random
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal

from market.domain.local_price import (
    MAX_RATIO,
    MIN_RATIO,
    SYNTHETIC_MARK,
    CoffeeType,
    LocalPriceObservation,
    Quality,
    is_synthetic,
)
from market.domain.quintal_price import TWO_DECIMALS

# Compradores de café de Jaén que dio el equipo (10/12/2026). Los PRECIOS son inventados: cada
# nombre lleva «(sintético)» para que nadie crea que esa empresa pagó ese monto.
BUYERS = (
    "Villa Cofe",
    "Flor de Café",
    "Improcoffee",
    "Asprogro",
    "Asocoffee",
    "Gold Coffee Perú",
    "Imperial",
    "Aprocaes",
    "Faical Coffee",
    "El Sabor del Café E.I.R.L.",
)
SYNTHETIC_SUFFIX = f"({SYNTHETIC_MARK})"
SYNTHETIC_LOCATION = "Jaén (precios sintéticos de demostración)"

__all__ = ["ExchangeDay", "generate_observations", "is_synthetic", "synthetic_names"]

# Porcentaje de la bolsa (S/ por quintal de café verde) que se paga por quintal de pergamino,
# según la calidad. Calibrado con los precios que dieron compradores de Jaén al equipo:
# bueno S/ 1050, regular S/ 1000 y corriente S/ 970 con la bolsa en S/ 970.
TYPICAL_RATIO = {
    Quality.GOOD: 1.08,
    Quality.REGULAR: 1.03,
    Quality.COMMON: 1.00,
}
DAILY_PROBABILITY = 0.85  # no todos los compradores se consultan todos los días
GRADED_PROBABILITY = 0.5  # a veces también dan el precio de bueno y de corriente


def synthetic_names(count: int = len(BUYERS)) -> list[str]:
    return [f"{name} {SYNTHETIC_SUFFIX}" for name in BUYERS[:count]]


@dataclass(frozen=True)
class ExchangeDay:
    """Precio real de la bolsa de un día hábil, en S/ por quintal."""

    moment: datetime  # hora en que se «anota» el precio ese día
    exchange_soles: Decimal


def generate_observations(
    days: Sequence[ExchangeDay], names: Sequence[str], seed: int | None = None
) -> list[LocalPriceObservation]:
    """Cada comprador tiene su propio nivel de precio y una variación diaria.

    Siempre se anota el precio de calidad regular (el de referencia) y, algunos días, también
    el de bueno y el de corriente. Todo es café convencional: la app ya no separa por tipo.
    """
    rng = random.Random(seed)
    # Diferencia propia de cada comprador frente al promedio (unos pagan algo más que otros)
    style = {name: rng.gauss(0, 0.012) for name in names}
    observations = []
    for day in days:
        for name in names:
            if rng.random() > DAILY_PROBABILITY:
                continue
            moment = day.moment + timedelta(minutes=rng.randint(0, 300))
            for quality, typical in TYPICAL_RATIO.items():
                if quality is not Quality.REGULAR and rng.random() > GRADED_PROBABILITY:
                    continue
                ratio = typical + style[name] + rng.gauss(0, 0.005)
                ratio = min(max(ratio, float(MIN_RATIO) + 0.01), float(MAX_RATIO) - 0.01)
                paid = (day.exchange_soles * Decimal(str(ratio))).quantize(TWO_DECIMALS)
                observations.append(
                    LocalPriceObservation(
                        moment,
                        name,
                        CoffeeType.CONVENTIONAL,
                        paid,
                        day.exchange_soles,
                        quality=quality,
                    )
                )
    return observations

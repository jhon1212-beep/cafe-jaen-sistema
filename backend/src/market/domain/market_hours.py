"""Horario de la bolsa de Nueva York para el café arábica (ICE, contrato C)."""

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, tzinfo
from functools import cache
from zoneinfo import ZoneInfo

NEW_YORK = ZoneInfo("America/New_York")


def _nth_weekday(year: int, month: int, weekday: int, n: int) -> date:
    """El n-ésimo día de la semana del mes (n = -1: el último)."""
    if n > 0:
        first = date(year, month, 1)
        return first + timedelta(days=(weekday - first.weekday()) % 7 + 7 * (n - 1))
    last = date(year + month // 12, month % 12 + 1, 1) - timedelta(days=1)
    return last - timedelta(days=(last.weekday() - weekday) % 7)


def _observed(day: date) -> date:
    """Si el feriado cae sábado se descansa el viernes; si cae domingo, el lunes."""
    if day.weekday() == 5:
        return day - timedelta(days=1)
    if day.weekday() == 6:
        return day + timedelta(days=1)
    return day


def _easter(year: int) -> date:
    """Domingo de Pascua (calendario gregoriano, algoritmo anónimo de Meeus)."""
    a, b, c = year % 19, year // 100, year % 100
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    m = (32 + 2 * e + 2 * i - h - k) % 7
    n = (a + 11 * h + 22 * m) // 451
    month, day = divmod(h + m - 7 * n + 114, 31)
    return date(year, month, day + 1)


@cache
def coffee_holidays(year: int) -> dict[date, str]:
    """Días sin negociación del café C en ICE Futures U.S.

    Coincide con el calendario oficial de 2026 (Año Nuevo, Martin Luther King, Presidentes,
    Viernes Santo, Memorial Day, Juneteenth, Independencia, Trabajo, Acción de Gracias y
    Navidad); para años sin calendario publicado se aplican las mismas reglas.
    """
    days = {
        _observed(date(year, 1, 1)): "Año Nuevo",
        _nth_weekday(year, 1, 0, 3): "Día de Martin Luther King",
        _nth_weekday(year, 2, 0, 3): "Día de los Presidentes",
        _easter(year) - timedelta(days=2): "Viernes Santo",
        _nth_weekday(year, 5, 0, -1): "Memorial Day",
        _observed(date(year, 6, 19)): "Juneteenth",
        _observed(date(year, 7, 4)): "Día de la Independencia",
        _nth_weekday(year, 9, 0, 1): "Día del Trabajo",
        _nth_weekday(year, 11, 3, 4): "Día de Acción de Gracias",
        _observed(date(year, 12, 25)): "Navidad",
    }
    # Año Nuevo en sábado no se recupera el viernes 31 de diciembre del año anterior
    return {day: name for day, name in days.items() if day.year == year}


@dataclass(frozen=True)
class MarketHours:
    """Indica si la bolsa está abierta. Valores por defecto: 04:15–13:30 de Nueva York.

    Se usa la hora de Nueva York para que el cambio de horario de verano no afecte:
    en Lima la apertura cae a las 03:15 o 04:15 según la época del año.
    """

    opens: time = time(4, 15)
    closes: time = time(13, 30)

    def is_open(self, moment: datetime) -> bool:
        local = moment.astimezone(NEW_YORK)
        if local.weekday() >= 5:  # sábado y domingo no hay negociación
            return False
        if self.holiday(local.date()) is not None:  # feriado en EE. UU.: ICE no negocia café
            return False
        return self.opens <= local.time() < self.closes

    @staticmethod
    def holiday(day: date) -> str | None:
        """Nombre del feriado si ese día (de Nueva York) no hay negociación del café C."""
        return coffee_holidays(day.year).get(day)

    def holiday_at(self, moment: datetime) -> str | None:
        return self.holiday(moment.astimezone(NEW_YORK).date())

    @staticmethod
    def trading_day(moment: datetime) -> date:
        """Día de negociación al que pertenece una cotización (fecha de Nueva York)."""
        return moment.astimezone(NEW_YORK).date()

    def session_in(self, day: date, zone: tzinfo) -> tuple[datetime, datetime]:
        """Apertura y cierre de un día en otra zona horaria (en Lima cambian con el horario de
        verano de Nueva York: 04:15–13:30 de noviembre a marzo y 03:15–12:30 el resto del año)."""
        opens = datetime.combine(day, self.opens, tzinfo=NEW_YORK).astimezone(zone)
        return opens, datetime.combine(day, self.closes, tzinfo=NEW_YORK).astimezone(zone)

    def close_of(self, day: date) -> datetime:
        """Hora de cierre de un día de negociación (para cierres diarios sin hora)."""
        return datetime.combine(day, self.closes, tzinfo=NEW_YORK)

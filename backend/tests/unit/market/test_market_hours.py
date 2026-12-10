"""PA-02-3 (HU02): horario de la bolsa de Nueva York (ICE, café arábica)."""

from datetime import date, datetime

import pytest

from market.domain.market_hours import MarketHours
from tests.fakes import LIMA


@pytest.mark.parametrize(
    ("moment", "is_open"),
    [
        (datetime(2026, 11, 4, 4, 14, tzinfo=LIMA), False),  # 04:14 NY (horario de invierno)
        (datetime(2026, 11, 4, 4, 15, tzinfo=LIMA), True),  # apertura
        (datetime(2026, 11, 4, 13, 29, tzinfo=LIMA), True),
        (datetime(2026, 11, 4, 13, 30, tzinfo=LIMA), False),  # cierre
        (datetime(2026, 10, 21, 3, 20, tzinfo=LIMA), True),  # en verano abre a las 03:15 de Lima
        (datetime(2026, 11, 7, 10, 0, tzinfo=LIMA), False),  # sábado
    ],
)
def test_knows_when_new_york_market_is_open(moment: datetime, is_open: bool) -> None:
    assert MarketHours().is_open(moment) is is_open


def test_trading_day_uses_new_york_date() -> None:
    # En horario de verano Nueva York va una hora adelante de Lima: ya es 22/10 allá
    late_in_lima = datetime(2026, 10, 21, 23, 30, tzinfo=LIMA)

    assert MarketHours.trading_day(late_in_lima) == date(2026, 10, 22)


@pytest.mark.parametrize(
    ("day", "opens", "closes"),
    [
        (date(2026, 11, 26), "04:15", "13:30"),  # Nueva York en horario de invierno: misma hora
        (date(2027, 3, 15), "03:15", "12:30"),  # desde el 14/03/2027, horario de verano
    ],
)
def test_session_in_lima_follows_new_york_daylight_saving(
    day: date, opens: str, closes: str
) -> None:
    start, end = MarketHours().session_in(day, LIMA)

    assert (f"{start:%H:%M}", f"{end:%H:%M}") == (opens, closes)


@pytest.mark.parametrize(
    ("day", "name"),
    [
        (date(2026, 11, 26), "Día de Acción de Gracias"),
        (date(2026, 4, 3), "Viernes Santo"),
        (date(2026, 7, 3), "Día de la Independencia"),  # el 4 cayó sábado
        (date(2026, 1, 19), "Día de Martin Luther King"),
        (date(2026, 12, 25), "Navidad"),
        (date(2027, 3, 26), "Viernes Santo"),
    ],
)
def test_knows_ice_coffee_holidays(day: date, name: str) -> None:
    assert MarketHours.holiday(day) == name


def test_market_is_closed_on_a_us_holiday_even_at_trading_hours() -> None:
    thanksgiving = datetime(2026, 11, 26, 9, 0, tzinfo=LIMA)  # jueves, 09:00 en Nueva York
    assert MarketHours().is_open(thanksgiving) is False
    assert MarketHours().holiday_at(thanksgiving) == "Día de Acción de Gracias"


def test_canadian_holidays_do_not_close_the_coffee_market() -> None:
    # 12/10/2026 (Acción de Gracias en Canadá) y 11/11 (Veteranos): ICE sí negocia café
    assert MarketHours().is_open(datetime(2026, 10, 12, 9, 0, tzinfo=LIMA)) is True
    assert MarketHours.holiday(date(2026, 11, 11)) is None

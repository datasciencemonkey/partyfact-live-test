from datetime import date

from src.today_date import today_date


def test_today_date_returns_today() -> None:
    result = today_date()
    assert isinstance(result, date)
    assert result == date.today()

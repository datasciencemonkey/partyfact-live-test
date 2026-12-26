from datetime import date

from src.todays_date import todays_date


def test_todays_date_formats_given_date() -> None:
    assert todays_date(date(2026, 12, 26)) == "2026-12-26"


def test_todays_date_defaults_to_today() -> None:
    assert todays_date() == date.today().isoformat()

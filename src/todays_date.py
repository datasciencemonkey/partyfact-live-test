from datetime import date


def todays_date(today: date | None = None) -> str:
    """Return today's date as an ISO 8601 string (YYYY-MM-DD)."""
    return (today or date.today()).isoformat()


if __name__ == "__main__":
    print(todays_date())

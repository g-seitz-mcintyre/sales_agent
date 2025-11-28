from datetime import date, datetime

from strands import tool


@tool
def recency_calculator(date_string: str) -> int:
    """Calculate the recency of a given date.

    Args:
        date: The date to calculate the recency for (in 'YYYY-MM' or 'YYYY-MM-DD' format)
    Returns:
        The recency of the given date in a human-readable format
    """

    today = date.today()

    try:
        if len(date_string) == 7:
            d = datetime.strptime(date_string, "%Y-%m").date()
        else:
            d = datetime.strptime(date_string, "%Y-%m-%d").date()
    except ValueError:
        return None

    age_in_days = (today - d).days

    if age_in_days < 30:
        return "less than 30 days ago"
    elif age_in_days < 60:
        return "1-2 months ago"
    elif age_in_days < 90:
        return "3 months ago"
    elif age_in_days < 180:
        return "4-6 months ago"
    elif age_in_days < 365:
        return "7-12 months ago"
    else:
        return "more than a year ago"

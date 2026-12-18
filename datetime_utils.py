from datetime import datetime

def get_current_date():
    """Return the current date in a readable format."""

    current_date = datetime.now()
    return current_date.strftime("%d %B %Y")


def get_current_time():
    """Return the current time in a readable format."""

    current_time = datetime.now()
    return current_time.strftime("%I:%M:%S %p")

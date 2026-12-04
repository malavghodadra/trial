
>>> import calendar
... 
... def fetch_month_calendar(year: int, month: int) -> str:
...     if not (1 <= month <= 12):
...         raise ValueError("Month must be between 1 and 12")
...     return calendar.month(year, month)
... 
... if __name__ == "__main__":
...     year = int(input("Enter year (e.g., 2026): "))
...     month = int(input("Enter month (1-12): "))
...     print(fetch_month_calendar(year, mont)

import datetime


def is_valid_date(day, month, year):
    try:
        datetime.date(year, month, day)
    except ValueError:
        return False
    return True


day = int(input())
month = int(input())
year = int(input())
print(is_valid_date(day, month, year))

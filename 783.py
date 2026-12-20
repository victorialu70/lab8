import datetime

year, month, day = map(int, input().split())
hour, minute, second = map(int, input().split())
given_time = datetime.datetime(year, month, day, hour, minute, second)
difference = abs(datetime.datetime.now() - given_time)
hours, rest = divmod(difference.seconds, 3600)
minutes, seconds = divmod(rest, 60)
print(f"{difference.days} days, {hours} hours, {minutes} minutes, {seconds} seconds")

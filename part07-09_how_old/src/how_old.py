# Write your solution here
from datetime import datetime

day = int(input("Day: "))
month = int(input("Month: "))
year = int(input("Year: "))

birth_date = datetime(year, month, day, 00, 00)

eve_of_new_millennium = datetime(1999, 12, 31, 00, 00)

difference = eve_of_new_millennium - birth_date
difference_in_days = difference.days

if difference_in_days > 0:
    print(f"You were {difference_in_days} days old on the eve of the new millennium.")
elif difference_in_days < 0:
    print("You weren't born yet on the eve of the new millennium.")
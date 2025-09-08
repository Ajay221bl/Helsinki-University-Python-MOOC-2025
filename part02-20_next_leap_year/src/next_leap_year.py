# Write your solution here
user_year = int(input("Year:"))
next_year = user_year + 1

def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

while not is_leap_year(next_year):
    next_year += 1

print(f"The next leap year after {user_year} is {next_year}")
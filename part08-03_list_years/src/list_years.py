# Write your solution here
from datetime import date

def list_years(dates: list):
    years = []
    for datei in dates:
        years.append(datei.year)

    return sorted(years)


if __name__ == "__main__":
    date1 = date(2019, 2, 3)
    date2 = date(2006, 10, 10)
    date3 = date(1993, 5, 9)
    dates = [date1, date2, date3]
    years = list_years(dates)
    print(years)
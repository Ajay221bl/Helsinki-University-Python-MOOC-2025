# Write your solution here
from datetime import datetime, timedelta
def calc_screentime():
    file = input("Filename: ")
    start_date = input("Starting date: ")
    num_of_days = int(input("How many days: "))
    print("Please type in screen time in minutes on each day (TV computer mobile):")
    screentime_data = {}
    for i in range(num_of_days):
        days = timedelta(days=i)
        parsed_date = datetime.strptime(start_date, "%d.%m.%Y")
        this_day = parsed_date + days
        date_string = this_day.strftime("%d.%m.%Y")
        screentime = input(f"Screen time {date_string}: ")
        screentime_parts = screentime.split(" ")
        screentime_data[date_string] = screentime_parts
    return storing_data_in_file(file, screentime_data)


def storing_data_in_file(txt_file, screentime_data):
    with open(txt_file, "w") as file:
        dates = list(screentime_data)
        file.write(f"Time period: {dates[0]}-{dates[-1]}\n")
        stats = statistics(screentime_data)
        file.write(f"Total minutes: {stats[0]}\n")
        file.write(f"Average minutes: {stats[1]}\n")
        for date, screentime in screentime_data.items():

            file.write(f"{date}: {"/".join(screentime)}\n")



def statistics(screentime_data):
    total_mins = 0
    for screentime in screentime_data.values():
        this_day_screentime = int(screentime[0]) + int(screentime[1]) + int(screentime[2])
        total_mins += this_day_screentime
    avg_screentime = total_mins / len(screentime_data)
    return (total_mins, avg_screentime)



calc_screentime()
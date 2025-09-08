# Write your solution here
# given two files:
    # first file records the start time of exam for every student
    # second file records information which also contains the submission
    # time for the exam for each student
    # the student can submit the exam multiple times within the same day
    # if student submits time after 3 hours of start time, he is declared
    # a cheater

# write a function that finds the cheaters based on the above criteria

from datetime import datetime, timedelta
def cheaters():
    with open("start_times.csv") as start_ts_file:
        cheaters = []
        for stu_start_info in start_ts_file:
            time_taken_for_completion = 0
            parts = stu_start_info.split(";")
            stu_name_in_start_file = parts[0].strip()
            start_time = parts[1].strip()
            start_time = datetime.strptime(start_time, "%H:%M")
            with open("submissions.csv") as end_ts_file:
                for stu_end_info in end_ts_file:
                    parts = stu_end_info.split(";")
                    stu_name_in_end_file = parts[0].strip()
                    end_time = parts[-1].strip()
                    end_time = datetime.strptime(end_time, "%H:%M")
                    if stu_name_in_start_file == stu_name_in_end_file:
                        difference = end_time - start_time
                        difference = (difference.seconds)/3600
                        
                        if difference > time_taken_for_completion:
                            time_taken_for_completion = difference
            
                if time_taken_for_completion > 3:
                    print(time_taken_for_completion)
                    cheaters.append(stu_name_in_start_file)
    return cheaters


#start_time = datetime.strptime("09:00", "%H:%M")
#end_time = datetime.strptime("16:05", "%H:%M")
#difference = end_time - start_time
#print(difference.seconds))


if __name__ == "__main__":
    result = cheaters()
    print(result)
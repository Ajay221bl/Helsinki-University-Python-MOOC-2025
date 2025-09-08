# Write your solution here

# seven numbers should be there
# numbers should be between 1 and 39 inclusive
# the header should be in the format: week x
# all the numbers should be intact i.e,
# a number should not repeat twice in the same week



def filter_incorrect():
    with open("correct_numbers.csv", "w") as correct_file:
        with open("lottery_numbers.csv") as file:
                for line in file:
                    line = line.strip()
                    try:
                        week_no_and_lottery_nums = line.split(";")
                        lottery_nums = week_no_and_lottery_nums[1].split(",")
                        week_format_info = week_no_and_lottery_nums[0].split(" ")
                        if len(week_format_info) != 2 or week_format_info[0].lower() != "week":
                            continue
                        #checking if the value of weeks is in range 1 and 52
                        try:
                            week_number = int(week_format_info[1])
                            if not (1 <= week_number <= 52):
                                continue
                        except ValueError:
                            continue
                        
                        #checking if the nums are 7 in count 
                        if len(lottery_nums) != 7:
                            continue

                        # checking if the value of nums is in range
                        try:
                            nums = [int(num) for num in lottery_nums]
                            if any(num < 1 or num > 39 for num in nums):
                                continue
                        except ValueError:
                            continue
                        #try:
                        #    for i in range(len(lottery_nums)):
                        #        lottery_nums[i] = int(lottery_nums[i])
                        #    for num in lottery_nums:
                        #        if num <1 or num >39:
                        #            continue
                        #except ValueError:
                        #    continue
                        # checking if the value of nums repeat or not
                        if len(set(lottery_nums)) != 7:
                            continue

                        correct_file.write(f"{line}\n")
                        print(line)

                    except ValueError:
                        continue

if __name__ == "__main__":
    filter_incorrect()

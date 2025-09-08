# write your code here
def filter_solutions():
    with open("correct.csv", "a") as correct_file,  open("correct.csv", "a") as incorrect_file:
        # Read solutions.csv
        with open("solutions.csv") as solutions_file:
            for line in solutions_file:
            #skip empty lines
                if not line.strip():
                    continue
                line  = line.strip()
            # split the line into parts
            parts = line.split(";")
            # extract expression and student answer
            expression = parts[1]
            stu_answer = parts[2]
            # compute correct answer
            if "+" in expression:
                numbers = expression.split("+")
                right_answer = int(numbers[0].strip()) + int(numbers[1].strip())
            elif "-" in expression:
                numbers = expression.split("-")
                right_answer = int(numbers[0].strip()) - int(numbers[1].strip())
            # write to appropriate file
            if right_answer == stu_answer:
                target_file = correct_file
            else:
                target_file = incorrect_file
            target_file.write(line)


if __name__ == "__main__":
    filter_solutions()

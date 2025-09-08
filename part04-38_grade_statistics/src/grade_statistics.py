# Write your solution here
def collection():
    students_points = []
    while True:
        marks_details = input("Exam points and exercises completed: ")
        if marks_details == "":
            break
        else:
            exam_pts_exercises_pts = marks_details.split(" ")
            points_out_of_30 = int(exam_pts_exercises_pts[0]) + int(exam_pts_exercises_pts[1]) //10
            if int(exam_pts_exercises_pts[0]) >= 10:
                students_points.append(str(points_out_of_30))
            else:
                students_points.append(str(points_out_of_30 ) + "F")
    return students_points





def average_of_points(points_list):
    sum = 0
    for points in points_list:
        if "F" not in points:
            sum += int(points)
        else:
            points= points[:len(points)-1]
            sum += int(points)
        average = sum / len(points_list)
    return average


def perct_of_stu_passed(points_list):
    num_failed_students = 0
    for points in points_list:
        if "F" not in points:
            if int(points) < 15:
                num_failed_students += 1
        else:
            num_failed_students +=1 
    pass_stu_perct = round(((len(points_list) - num_failed_students) / len(points_list)) * 100, 1)
    return pass_stu_perct


def distri_of_grades(points_list):
    print("Grade distribution:")
    grade_five = 0
    grade_four = 0
    grade_three = 0
    grade_two = 0
    grade_one = 0
    grade_zero = 0
    for points in points_list:
        if "F" in points:
            grade_zero +=1
        elif int(points) < 15:
            grade_zero += 1
        elif int(points) >= 15 and int(points) < 18:
            grade_one += 1
        elif int(points) >= 18 and int(points) < 21:
            grade_two += 1
        elif int(points) >=21 and int(points) < 24:
            grade_three += 1
        elif int(points) >= 24 and int(points) < 28:
            grade_four +=1
        elif int(points) >= 28 and int(points) <= 30:
            grade_five += 1
    grades_freq = [grade_zero, grade_one, grade_two, grade_three, grade_four, grade_five]
    for i in range(len(grades_freq)):
        grade_num = len(grades_freq)-1-i
        print(f"  {grade_num}: {"*" * grades_freq[grade_num]}")


students_points = collection()
points_average = average_of_points(students_points)
pass_percentage = perct_of_stu_passed(students_points)



def main():
    print("Statistics:")
    print(f"Points average: {points_average}")
    print(f"Pass percentage: {pass_percentage}")
    distri_of_grades(students_points)
    


main()
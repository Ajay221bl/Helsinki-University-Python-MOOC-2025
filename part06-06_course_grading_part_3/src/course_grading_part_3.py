# write your solution here
def extract_student_info(csv_file):
    students_data = {}
    with open(csv_file) as new_file:
        for line in new_file:
            parts = line.split(";")
            if parts[0] == "id":
                continue
            students_data[parts[0]] = [parts[1].strip(), parts[2].strip()]
    return students_data
            


def extract_exercises_info(csv_file):
    exercises_data = {}
    with open(csv_file) as new_file:
        for line in new_file:
            parts = line.split(";")
            if parts[0] == "id":
                continue
            exercises_data[parts[0]] = int(parts[1].strip()) + int(parts[2].strip())+ int(parts[3].strip())+ int(parts[4].strip())+ int(parts[5].strip())+ int(parts[6].strip())+ int(parts[7].strip())
    return exercises_data



def extract_exams_info(csv_file):
    exams_data = {}
    with open(csv_file) as new_file:
        for line in new_file:
            parts = line.split(";")
            if parts[0] == "id":
                continue
            exams_data[parts[0]] = int(parts[1].strip()) + int(parts[2].strip()) + int(parts[3].strip())
    return exams_data



def main():
    if True:
        students_info_file = input("Student information: ")
        exercises_info_file = input("Exercises completed: ")
        exams_info_file = input("Exam points: ")
    else:
        student_info_file = "students1.csv"
        exercises_info_file = "exercises1.csv"
        exams_info_file = "exam_points1.csv"


    students_info = extract_student_info(students_info_file)
    exercises_info = extract_exercises_info(exercises_info_file)
    exams_info = extract_exams_info(exams_info_file)

    display_stats(students_info, exercises_info, exams_info)
            


    
def display_stats(students_info: dict, exercises_info: dict, exams_info: dict):
    print(f"{"name": <30}{"exec_nbr": <10}{"exec_pts.": <10}{"exm_pts.": <10}{"tot_pts.": <10}{"grade": <10}")
    for key, (first, last) in students_info.items():
        grade = 0
        if key in exercises_info and key in exams_info:
            exam_points = exams_info[key]
            exercise_marks = exercises_info[key]
            perct_exercises_done = (exercises_info[key]/40)*100
            if perct_exercises_done >=100:
                exercise_points  = 10
            elif perct_exercises_done >=90:
                exercise_points  = 9
            elif perct_exercises_done >=80:
                exercise_points  = 8
            elif perct_exercises_done >=70:
                exercise_points  = 7
            elif perct_exercises_done >=60:
                exercise_points  = 6
            elif perct_exercises_done >=50:
                exercise_points  = 5
            elif perct_exercises_done >=40:
                exercise_points  = 4
            elif perct_exercises_done >=30:
                exercise_points  = 3
            elif perct_exercises_done >=20:
                exercise_points  = 2
            elif perct_exercises_done >=10:
                exercise_points  = 1
            elif perct_exercises_done >=0:
                exercise_points  = 0
            
            total_points = exam_points + exercise_points
            if total_points >=0 and total_points <= 14:
                grade = 0
            elif total_points >=15 and total_points <= 17:
                grade = 1
            elif total_points >=18 and total_points <= 20:
                grade = 2
            elif total_points >=21 and total_points <= 23:
                grade = 3
            elif total_points >=24 and total_points <= 27:
                grade = 4
            elif total_points >=28:
                grade = 5
            
            full_name = f"{first} {last}"
            print(f"{full_name: <30}{exercise_marks: <10}{exercise_points: <10}{exam_points: <10}{total_points: <10}{grade: <10}")
        

main()
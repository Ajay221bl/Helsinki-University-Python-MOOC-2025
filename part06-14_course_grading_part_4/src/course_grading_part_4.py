# write your code here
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


def extract_course_info(txt_file):
    course_info = []
    with open(txt_file) as file:
        for line in file:
            parts = line.split(":")
            course_info.append(parts[-1].strip())
    return f"{course_info[0]}, {course_info[1]} credits"

def extracting_display_stats(extracted_students_info: dict, extracted_exercises_info: dict, extracted_exams_info: dict):
    display_stats = []
    display_stats.append(f"{"name": <30}{"exec_nbr": <10}{"exec_pts.": <10}{"exm_pts.": <10}{"tot_pts.": <10}{"grade": <10}")
    for key, (first, last) in extracted_students_info.items():
        grade = 0
        if key in extracted_exercises_info and key in extracted_exams_info:
            exam_points = extracted_exams_info[key]
            exercise_marks = extracted_exercises_info[key]
            perct_exercises_done = (extracted_exercises_info[key]/40)*100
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
            display_stats.append(f"{full_name: <30}{exercise_marks: <10}{exercise_points: <10}{exam_points: <10}{total_points: <10}{grade: <10}")
    return display_stats

def extracting_display_stats_for_csv_file(extracted_students_info: dict, extracted_exercises_info: dict, extracted_exams_info: dict):
    display_stats = []
    
    for key, (first, last) in extracted_students_info.items():
        student_info = []
        grade = 0
        if key in extracted_exercises_info and key in extracted_exams_info:
            student_info.append(str(key))
            exam_points = extracted_exams_info[key]
       
            perct_exercises_done = (extracted_exercises_info[key]/40)*100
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
            student_info.append(full_name)
            student_info.append(str(grade))
        display_stats.append(student_info)
           
    return display_stats
    

def main():
    if True:
        students_info_file = input("Student information: ")
        exercises_info_file = input("Exercises completed: ")
        exams_info_file = input("Exam points: ")
        course_info = input("Course information: ")
    else:
        student_info_file = "students1.csv"
        exercises_info_file = "exercises1.csv"
        exams_info_file = "exam_points1.csv"
        course_info = "course1.txt"
    

    extracted_students_info = extract_student_info(students_info_file)
    extracted_exercises_info = extract_exercises_info(exercises_info_file)
    extracted_exams_info = extract_exams_info(exams_info_file)
    extracted_course_info = extract_course_info(course_info)

    course_info_header = extracted_course_info
    border = "="* len(course_info_header)
    stats = extracting_display_stats(extracted_students_info, extracted_exercises_info, extracted_exams_info)
    with open("results.txt", "w") as file:
        file.write(f"{course_info_header}\n")
        file.write(f"{border}\n")
        for i in range(len(stats)):
            file.write(f"{stats[i]}\n")

    with open("results.csv", "w") as file:
        students_information = extracting_display_stats_for_csv_file(extracted_students_info, extracted_exercises_info, extracted_exams_info)
        for info in students_information:
            string = ";".join(info)
            file.write(f"{string}\n")






    

    
            


    

        

main()










# Write your solution here

def add_student(database: dict, student):
    database[student] = []



        
def add_course(database: dict, student, new_course_info: tuple):
    if new_course_info[1] == 0:
        return
    new_course_name, new_grade = new_course_info
    for i, (course_name, course_grade) in enumerate(database[student]):
        if new_course_name == course_name:
            # Replace if new grade is higher
            if new_grade > course_grade:
                database[student][i] = new_course_info
            return
            
    database[student].append(new_course_info)
   
  

def print_student(database: dict, student):
    if student not in database:
        print(f"{student}: ", end="")
        print("no such person in the database")
    if student in database:
        print(f"{student}:")
        if len(database[student]) == 0:
            print(" no completed courses")
        else:
            print(f" {len(database[student])} completed courses:")
            grades_sum = 0
            for i in range(len(database[student])):
                course = database[student][i][0]
                grade = database[student][i][1]
                print(f"  {course} {grade}")
                grades_sum += grade
            average = grades_sum / len(database[student])
            print(f" average grade{average: .1f}")


def summary(database):
    # num of students in database
    print(f"students {len(database)}")
    current_most_courses_completed = 0
    most_courses_student = ""
    #finding student with most number of courses and how many courses he has
    for student, courses in database.items():
        if len(courses) > current_most_courses_completed:
            current_most_courses_completed = len(courses)
            most_courses_student = student
    print(f"most courses completed {current_most_courses_completed} {most_courses_student}")
    # finding out which student has the highest average among his/her courses and what's the average
    highest_average_of_grades = 0
    student_with_highest_avg = ""
    for student, courses in database.items():
        current_sum_of_grades = 0
        for course in courses:
            current_sum_of_grades += course[1]
        current_student_average_grade = current_sum_of_grades/ len(courses)
        if current_student_average_grade > highest_average_of_grades:
            highest_average_of_grades = current_student_average_grade
            student_with_highest_avg = student
    print(f"best average grade {highest_average_of_grades} {student_with_highest_avg}")
    
if __name__ == "__main__":
    students = {}
    add_student(students, "Peter")
    add_student(students, "Eliza")
    add_course(students, "Peter", ("Data Structures and Algorithms", 1))
    add_course(students, "Peter", ("Introduction to Programming", 1))
    add_course(students, "Peter", ("Advanced Course in Programming", 1))
    add_course(students, "Eliza", ("Introduction to Programming", 5))
    add_course(students, "Eliza", ("Introduction to Computer Science", 4))
    summary(students)
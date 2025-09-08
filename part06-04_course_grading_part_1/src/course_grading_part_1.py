# write your solution here


def names(students_data_file):

    names = {}
    with open(students_data_file) as new_file:
        for line in new_file:
            parts = line.split(';')
            if parts[0] == "id":
                continue
            names[parts[0]] = parts[1].strip() +" " + parts[2].strip()
    return names


def exercises(exercises_data_file):
    exercises = {}
    with open(exercises_data_file) as new_file:
        for line in new_file:
            parts = line.split(";")
            if parts[0] == "id":
                continue
            exercises[parts[0]] = int(parts[1].strip()) + int(parts[2].strip()) + int(parts[3].strip())+ int(parts[4].strip())+ int(parts[5].strip())+ int(parts[6].strip())+ int(parts[7].strip())
    return exercises


def main():
    if True:  
        students_data_file = input("Student information: ")
        exercises_data_file = input("Exercises completed: ")

    else:
        students_data_file = "students1.csv"
        exercises_data_file = "exercises1.csv"

    exercisess = exercises(exercises_data_file)
    namess = names(students_data_file)
    for id, student_name in namess.items():
        if id in exercisess:
            print(student_name, exercisess[id])


main()
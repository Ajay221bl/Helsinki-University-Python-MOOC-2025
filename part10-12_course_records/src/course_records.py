# write your code here
import math
# class for user interface
class AppLogic:
    def __init__(self):
        self.__course_Collection = CourseCollection()
        self.__statistics = Statistics(self.__course_Collection)

    
    def add_course(self):
        course = input("course: ")
        grade = int(input("grade: "))
        credits = int(input("credits: "))
        self.__course_Collection.add_course(course, grade, credits)
    
    def search(self):
        course = input("course: ")
        result = self.__course_Collection.get_course_data(course)
        if result == None:
            print("no entry for this course")
            return
    
        grade = result.grade()
        credits = result.credits()

        print(f"{course} ({credits} cr) grade {grade}")





    def execute(self):
        print("1 add course")
        print("2 get course data")
        print("3 statistics")
        print("0 exit")
        while True:
            command = int(input("command: "))
            if command == 1:
                self.add_course()
            elif command == 2:
                self.search()
            elif command == 3:
                self.__statistics.information()
            elif command == 0:
                break

            

# class for implementing statistics
class Statistics:
    def __init__(self, course_collection):
        self.__courseCollection = course_collection
        

    def information(self):
        num_of_completed_courses = len(self.__courseCollection.courses())
        courses = self.__courseCollection.courses()
        total_credits = 0
        grade_total = 0
        for course in courses:
            total_credits += courses[course].credits()
            grade_total += courses[course].grade()
        
        mean = grade_total / num_of_completed_courses
        mean = round(mean,1)

        grade_distribution = {5:0, 4:0, 3:0, 2:0, 1:0}
        for course in courses:
            grade_distribution[courses[course].grade()] +=1 
        
        print(f"{num_of_completed_courses} completed courses, a total of {total_credits} credits")
        print(f"mean {mean}")
        print("grade distribution")
        for grade, freq in grade_distribution.items():
            print(f"{grade}: {"x"* freq}")
        
# class for storing courses
class CourseCollection():
    def __init__(self):
        self.__courses = {}
    
    def add_course(self, course, grade, credits):
        if course not in self.__courses:
            self.__courses[course] = Course(course)
        self.__courses[course].add_grade(grade)
        self.__courses[course].add_credits(credits)



    def get_course_data(self, course):
        if course not in self.__courses:
            return None
        return self.__courses[course]
    
    def courses(self):
        return self.__courses
    

    

# class for creating course objects
class Course:
    def __init__(self, name):

        self.__name = name
        self.__grade = None
        self.__credits = None

    def name(self):
        return self.__name
    
    def add_grade(self, grade):
        if self.__grade == None or self.__grade < grade:
            self.__grade = grade
            return
        elif self.__grade > grade:
            return
    
    def add_credits(self, credits):
        self.__credits = credits

    def grade(self):
        return self.__grade

    def credits(self):
        return self.__credits



application = AppLogic()

application.execute()



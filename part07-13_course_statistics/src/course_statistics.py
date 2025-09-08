# Write your solution here
import urllib.request
import json
import math
def retrieve_all():
    my_request = urllib.request.urlopen("https://studies.cs.helsinki.fi/stats-mock/api/courses")
    courses = json.load(my_request)

    active_courses = []
    for course in courses:
        if course["enabled"]:

            active_courses.append((course["fullName"],
                                   course["name"],
                                   course["year"],
                                   sum(course["exercises"])))
    return active_courses
            
def retrieve_course(course_name: str):
    url = f"https://studies.cs.helsinki.fi/stats-mock/api/courses/{course_name}/stats"
    my_request = urllib.request.urlopen(url)
    course_info = json.load(my_request)
    print(course_info)
    stats_dict = {}
    stats_dict["weeks"] = len(course_info)
    max_stu = 0
    exer_total = 0
    total_hours = 0
    for week, info in course_info.items():
        if info["students"] > max_stu:
            max_stu = info["students"]
        total_hours += info["hour_total"]
        exer_total += info["exercise_total"]

    stats_dict["students"] = max_stu
    stats_dict["hours"] = total_hours
    stats_dict["hours_average"] = math.floor(total_hours / max_stu)
    stats_dict["exercises"] = exer_total
    stats_dict["exercises_average"] = math.floor(exer_total / max_stu)
    return stats_dict





if __name__ == "__main__":
    print(retrieve_all())
    
  
    print(retrieve_course("docker2019"))

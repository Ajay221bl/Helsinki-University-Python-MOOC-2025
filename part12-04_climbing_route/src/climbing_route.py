class ClimbingRoute:
    def __init__(self,name, length, grade):
        self.name = name
        self.length = length
        self.grade = grade
    
    def __str__(self):
        return f"{self.name}, length {self.length} metres, grade {self.grade}"


def sort_by_length(routes: list):
    def by_length(route: ClimbingRoute):
        return route.length
    return sorted(routes, key=by_length, reverse=True)

def sort_by_difficulty(routes: list):
    def by_difficulty(route: ClimbingRoute):
        return (route.grade, route.length)
    
    return sorted(routes, key=by_difficulty , reverse=True)





if __name__ == "__main__":
    r1 = ClimbingRoute("Small steps", 13, "6A+")
    r2 = ClimbingRoute("Edge", 38, "6A+")
    r3 = ClimbingRoute("Bukowski", 9, "6A+")
    routes = [r1, r2, r3]

    for route in sort_by_difficulty(routes):
        print(route)


#Test failed
#ClimbingRouteTest: test_8_sort_by_difficulty_works_2
#When the following code is executed
#r1 = ClimbingRoute("Small steps", 13, "6A+")
#r2 = ClimbingRoute("Edge", 38, "6A+")
#r3 = ClimbingRoute("Bukowski", 9, "6A+")
#reply = sort_by_difficulty([r1, r2, r3])
#
#the following routes should be returned
#Edge, length 38 metres, grade 6A+
#Small steps, length 13 metres, grade 6A+
#Bukowski, length 9 metres, grade 6A+
#Now the function returns
#Small steps, length 13 metres, grade 6A+
#Edge, length 38 metres, grade 6A+
#Bukowski, length 9 metres, grade 6A+



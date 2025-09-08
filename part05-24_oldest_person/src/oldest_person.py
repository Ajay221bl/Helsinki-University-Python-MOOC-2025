# Write your solution here
def oldest_person(people: list):
    oldest_birth = people[0][1]
    oldest_pers = people[0][0]
    for i in range(1, len(people)):
        this_birth = people[i][1]
        if oldest_birth > this_birth:
            oldest_birth = this_birth
            oldest_pers = people[i][0]
    return oldest_pers
    
if __name__ == "__main__":
    p1 = ("Adam", 1977)
    p2 = ("Ellen", 1985)
    p3 = ("Mary", 1953)
    p4 = ("Ernest", 1997)
    people = [p1, p2, p3, p4]

    print(oldest_person(people))
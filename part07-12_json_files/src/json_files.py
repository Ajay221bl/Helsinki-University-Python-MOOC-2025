# Write your solution here
import json
def print_persons(filename: set):
    with open(filename) as file:
        data = file.read()

    people_info = json.loads(data)
    
    for person_info in people_info:
        print(person_info["name"], end=" ")
        print(f"{person_info["age"]} years", end= " ")
        print("(", end="")
        for i in range(len(person_info["hobbies"])):
            if i == len(person_info["hobbies"]) -1:
                print(f"{person_info["hobbies"][i]}", end="")
            else:
                print(f"{person_info["hobbies"][i]}, ", end = "")
            
        print(")")

if __name__ == "__main__":
    print_persons("file1.json")
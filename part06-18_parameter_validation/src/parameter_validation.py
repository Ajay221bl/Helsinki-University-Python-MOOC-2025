# Write your solution here
def new_person(name: str, age: int):
    parts = name.split(" ")
    if len(parts) < 2 or len(name) >40 or age < 0 or age > 150:
        raise ValueError
    return (name, age)


if __name__ == "__main__":
    name = "Andrew"
    age = 32
    print(new_person(name, age))

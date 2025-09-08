# WRITE YOUR SOLUTION HERE:
class Person:
    def __init__(self, name: str, height: int):
        self.name = name
        self.height = height

    def __str__(self):
        return self.name


class Room:
    def __init__(self):
        self.people = []
        self.combined_height = 0

    def add(self, person: Person):
        self.people.append(person)
        self.combined_height += person.height

    def is_empty(self):
        if self.people:
            return False
        return True
    
    def print_contents(self):

        print(f"There are {len(self.people)} persons in the room, and their combined height is {self.combined_height} cm")
        for person in self.people:
            print(f"{person.name} ({person.height} cm)")

    def shortest(self):
        if not self.people:
            return None
        shortest_person = self.people[0]
        shortest_height = self.people[0].height
        for person in self.people:
            if person.height < shortest_height:
                shortest_height = person.height
                shortest_person = person
        
        return shortest_person

    def remove_shortest(self):
        if not self.people:
            return None
        remove_this = self.people.pop(self.people.index(self.shortest()))
        self.combined_height -= remove_this.height

        return remove_this

if __name__ == "__main__":
    room = Room()

    room.add(Person("Lea", 183))
    room.add(Person("Kenya", 172))
    room.add(Person("Nina", 162))
    room.add(Person("Ally", 166))
    room.print_contents()

    print()

    removed = room.remove_shortest()
    print(f"Removed from room: {removed.name}")

    print()

    room.print_contents()

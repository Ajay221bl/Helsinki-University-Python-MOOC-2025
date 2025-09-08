
# Write your solution here:
class PhoneBook:
    def __init__(self):
        # the dictionary will now stor name -> Person object mappings
        self.__persons = {}

    def add_number(self, name: str, number: str):
        # If the person doesn't exist in the phonebook, create a new Person object
        if name not in self.__persons:
            self.__persons[name] = Person(name)

        # Add the number to the correct Person object
        self.__persons[name].add_number(number)

    
    def add_address(self, name: str, address: str):
        # If the person doesn't exist, create a new Person object
        if name not in self.__persons:
            self.__persons[name] = Person(name)
        
        # add the address to the correct Person object
        self.__persons[name].add_address(address)

    def get_entry(self, name: str):
        # Return the person object if it exists, otherwise return None.
        if not name in self.__persons:
            return None
        return self.__persons[name]

    def all_entries(self):
        return self.__persons
    



class Person:
    def __init__(self, name):
        self.__name = name
        self.__numbers = []
        self.__address = None
    
    def add_number(self, number):
        self.__numbers.append(number)
    
    def add_address(self, address):
        self.__address = address
    
    def name(self):
        return self.__name

    def address(self):
        return self.__address
    
    def numbers(self):
        return self.__numbers
    



class PhoneBookApplication:
    def __init__(self):
        self.__phonebook = PhoneBook()

    def help(self):
        print("commands: ")
        print("0 exit")
        print("1 add number")
        print("2 search")
        print("3 add address")



    def add_number(self):
        name = input("name: ")
        number = input("number: ")
        self.__phonebook.add_number(name, number)
    
    def add_address(self):
        name = input("name: ")
        address = input("address: ")
        self.__phonebook.add_address(name, address)

    def search(self):
        name = input("name: ")
        content = self.__phonebook.get_entry(name)
        if content == None:
            print("address unknown")
            print("number unknown")
            return 
 
        numbers = content.numbers()
        address = content.address()
        if not numbers:
            print("number unknown") 
        elif numbers:
            for number in numbers:
                print(number)       
        if address == None:
            print("address unknown")
        else:
            print(address)


    def execute(self):
        self.help()
        while True:
            print("")
            command = input("command: ")
            if command == "0":
                break
            elif command == "1":
                self.add_number()
            elif command == "2":
                self.search()
            elif command == "3":
                self.add_address()
            else:
                self.help()




# when testing, no code should be outside application except the following:
application = PhoneBookApplication()
application.execute()


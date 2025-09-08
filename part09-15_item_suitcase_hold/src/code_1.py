# Write your solution here:
class Item:
    def __init__(self, name: str, weight: int):
        if name != "":
            self.__name = name
        else:
            raise ValueError("Please enter a valid string")
        
        if weight > 0:
            self.__weight = weight
        else:
            raise ValueError("Weight cannot be negative")
    
    
    def __str__(self):
        return f"{self.__name} ({self.__weight} kg)"
    
    def name(self):
        return self.__name
    
    def weight(self):
        return self.__weight



class Suitcase:
    def __init__(self, max_weight: int):
        self.__max_weight = max_weight
        self.__items_dict = {}
    def max_weight(self):
        return self.__max_weight

    
    def items_dict(self):
        return self.__items_dict
    
    def add_item(self, item: Item):
        if item.weight() + sum(self.__items_dict.values()) <= self.__max_weight:
            self.__items_dict[item.name()] = item.weight()
            
  
            
    def __str__(self):
        if len(self.__items_dict) > 1 or len(self.__items_dict) == 0:
            return f"{len(self.__items_dict)} items ({sum(self.__items_dict.values())} kg)"
        else:
            return f"{len(self.__items_dict)} item ({sum(self.__items_dict.values())} kg)"

    def print_items(self):
        for name, weight in self.__items_dict.items():
            print(f"{name} ({weight} kg)")
    
    def heaviest_item(self):
        if not self.__items_dict:
            return None
        heaviest = max(self.__items_dict, key=self.__items_dict.get)
        heaviest_weight = self.__items_dict[heaviest]
        return f"{heaviest} ({heaviest_weight} kg)"
    

class CargoHold:
    def __init__(self, max_weight: int):
        self.__max_weight = max_weight
        self.suitcases = []

    def max_weight(self):
        return self.__max_weight
    
    def add_suitcase(self, case: Suitcase):
        all_the_items_weight = 0
        for suitcase in self.suitcases:
            all_the_items_weight += sum(suitcase.items_dict().values())
        if sum(case.items_dict().values()) + all_the_items_weight < self.__max_weight:
            self.suitcases.append(case)
        
    def __str__(self):
        all_the_items_weight = 0
        for suitcase in self.suitcases:
            all_the_items_weight += sum(suitcase.items_dict().values())

        if len(self.suitcases) > 1 and len(self.suitcases) ==0:
            return f"{len(self.suitcases)} suitcases, space for {self.__max_weight - all_the_items_weight} kg"
        elif len(self.suitcases) == 1:
            return f"{len(self.suitcases)} suitcase, space for {self.__max_weight - all_the_items_weight} kg"
    
    def print_items(self):
        items_dict = {}
        for suitcase in self.suitcases:
            for item, weight in suitcase.items_dict().items():
                if item in items_dict:
                    items_dict[item] += weight
                else:
                    items_dict[item] = weight
        for item, weight in items_dict.items():
            print(f"{item} ({weight} kg)")


if __name__ == "__main__":

   

    book = Item("ABC Book", 2)
    phone = Item("Nokia 3210", 1)
    brick = Item("Brick", 4)

    adas_suitcase = Suitcase(10)
    adas_suitcase.add_item(book)
    adas_suitcase.add_item(phone)

    peters_suitcase = Suitcase(10)
    peters_suitcase.add_item(brick)

    cargo_hold = CargoHold(1000)
    cargo_hold.add_suitcase(adas_suitcase)
    cargo_hold.add_suitcase(peters_suitcase)

    print("The suitcases in the cargo hold contain the following items:")
    cargo_hold.print_items()

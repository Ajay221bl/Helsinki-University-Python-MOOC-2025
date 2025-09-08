# Write your solution here:
class LunchCard:
    def __init__(self, balance: float):
        self.balance = balance
    
    def __str__(self):
        return f"The balance is{self.balance: .1f} euros"

    
    def eat_lunch(self):
         lunch_price = 2.60
         if self.balance >= lunch_price:
            self.balance -= lunch_price
    
    def eat_special(self):
        special_meal_price = 4.60
        if self.balance >= special_meal_price:
            self.balance -= special_meal_price


    def deposit_money(self, amount: float):
        if amount < 0:
            raise ValueError("You cannot deposit an amount of money less than zero")
        else:
            self.balance += amount



def main():
    peters_card = LunchCard(20)
    graces_card = LunchCard(30)
    peters_card.eat_special()
    graces_card.eat_lunch()
    print("Peter: ", end = "")
    print(peters_card)
    print("Grace: ", end = "")
    print(graces_card)
    peters_card.deposit_money(20)
    graces_card.eat_special()
    print("Peter: ", end="")
    print(peters_card)
    print("Grace: ", end="")
    print(graces_card)
    peters_card.eat_lunch()
    peters_card.eat_lunch()
    graces_card.deposit_money(50)
    print("Peter: ", end="")
    print(peters_card)
    print("Grace: ", end="")
    print(graces_card)
main()
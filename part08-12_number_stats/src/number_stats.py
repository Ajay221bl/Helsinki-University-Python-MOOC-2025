# Write your solution here!
class  NumberStats:
    def __init__(self):
        self.numbers = 0
        self.sum = 0
        
    def add_number(self, number:int):
        self.numbers += 1
        self.sum += number

    def count_numbers(self):
       return self.numbers

    def get_sum(self):
        return self.sum 
    
    def average(self):
        try:
            average = self.sum / self.numbers
            return average
        except:
            return 0

def main():
    print("Please type in integer numbers")
    stats = NumberStats()
    even_stats = NumberStats()
    odd_stats = NumberStats()
    while True:
        num = int(input())

        if num == -1:
            break
        elif num % 2 == 0:
            even_stats.add_number(num)
            stats.add_number(num)
        elif num % 2 != 0:
            odd_stats.add_number(num)
            stats.add_number(num)
        

    print(f"Sum of numbers: {stats.get_sum()}")
    print(f"Mean of numbers: {stats.average()}")
    print(f"Sum of even numbers: {even_stats.get_sum()}")
    print(f"Sum of odd numbers: {odd_stats.get_sum()}")
main()

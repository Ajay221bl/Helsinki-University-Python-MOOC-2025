# Write your solution here
import fractions
def fractionate(amount: int):
    result = []
    for i in range(amount):
        result.append(fractions.Fraction(1, amount))
    return result

if __name__ == "__main__":
    for p in fractionate(3):
        print(p)

    print()
    print(fractionate(5))
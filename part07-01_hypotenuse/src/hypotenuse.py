# Write your solution here
import math
def hypotenuse(leg1: float, leg2: float):
    hypo = math.sqrt((leg1)**2 + (leg2)**2)
    return hypo

if __name__ == "__main__":
    print(hypotenuse(3,4)) 
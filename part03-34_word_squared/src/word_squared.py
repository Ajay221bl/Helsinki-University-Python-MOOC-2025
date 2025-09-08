# Write your solution here
def squared(string, multiplier):
    long_string = string * multiplier * multiplier
    long_string = long_string[: multiplier*multiplier]
    rows = multiplier
    j = 0
    while rows > 0:
        strip = long_string[j: j+multiplier]
        print(strip)
        rows -= 1
        j += multiplier

if __name__ == "__main__":
    squared("aybabtu", 5)
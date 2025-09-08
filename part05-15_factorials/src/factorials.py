# Write your solution here
def factorials(n: int):
    factorials_dict = {}
    for i in range(1, n+1):
        calc_factorial = 1
        for j in range(i, 0, -1):
            calc_factorial *= j
        factorials_dict[i] = calc_factorial
    return factorials_dict

if __name__ == "__main__":
    k =  factorials(5)
    print(k[1])
    print(k[3])
    print(k[5])
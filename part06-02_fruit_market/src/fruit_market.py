# write your solution here

def read_fruits():
    with open("src/fruits.csv") as new_file:
        fruit_prices = {}
        for line in new_file:
            line.replace("\n", "")
            fruit_info = line.split(";")
            fruit_prices[fruit_info[0]] = float(fruit_info[1])
    return fruit_prices

if __name__ == "__main__":
    print(read_fruits())
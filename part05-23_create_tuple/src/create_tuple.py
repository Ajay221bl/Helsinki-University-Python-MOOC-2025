# Write your solution here
def create_tuple(x: int, y: int, z: int):
    greatest = max(x, y, z)
    smallest = min(x, y, z)
    sumed = sum([x, y, z])
    return (smallest, greatest, sumed)

if __name__ == "__main__":
    print(create_tuple(5, 3, -1))


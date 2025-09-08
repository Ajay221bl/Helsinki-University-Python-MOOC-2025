# Write your solution here
from random import choice

def roll(die: str):
    dieA = [3, 3, 3, 3, 3, 6]
    dieB = [2, 2, 2, 5, 5, 5]
    dieC = [1, 4, 4, 4, 4, 4]
    if die == "A":
        return choice(dieA)
    elif die == "B":
        return choice(dieB)
    elif die == "C":
        return choice(dieC)
    
def play(die1: str, die2: str, times: int):
    d1_wins = 0
    d2_wins = 0
    draw = 0
    for i in range(times):
            die1_result = roll(die1)
            die2_result = roll(die2)

            if die1_result > die2_result:
                d1_wins += 1
            elif die1_result < die2_result:
                d2_wins += 1
            elif die1_result == die2_result:
                draw += 1
    
    return (d1_wins, d2_wins,draw)
    





if __name__ == "__main__":
    for i in range(20):
        print(roll("A"), " ", end="")
    print()
    result = play("C", "A", 1000)
    print(result)



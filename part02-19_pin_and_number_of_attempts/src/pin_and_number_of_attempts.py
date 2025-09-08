# Write your solution here
pin = 4321
i = 1
while True:
    user_input = int(input("PIN:"))
    if user_input != pin:
        print("Wrong")
        i += 1
    else:
        break
if i ==1:
    print("Correct! It only took you one single attempt!")
else:
    print(f"Correct! It took you {i} attempts")
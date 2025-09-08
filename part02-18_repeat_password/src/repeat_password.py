# Write your solution here
password = input("Password: ")
while True:
    repeat_password = input("Repeat password: ")
    if password != repeat_password:
        print("They do not match!")
    else:
        break
print("User account created!")
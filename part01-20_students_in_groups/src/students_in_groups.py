# Write your solution here
num_of_students = int(input("How many students on the course?"))
desired_group_size = int(input("Desired group size?"))
if num_of_students % desired_group_size == 0:
    print(f"Number of groups formed: {num_of_students // desired_group_size}")
elif num_of_students % desired_group_size != 0:
    print(f"Number of groups formed: {num_of_students // desired_group_size +1}")
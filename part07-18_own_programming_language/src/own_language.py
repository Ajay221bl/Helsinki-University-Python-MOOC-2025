# Write your solution here
# lets write our own programming languaage executor
# the programming language executor should be able to:
# **print** a value
# **assign** a value to a **variable**
# **add** a value to a variable
# **subtract** a value from a variable
# **multiply** the variable with a value
# accept a **location value** and
# **jump to** that particular location
# assess a **condition** and based on that jumps to a location 
# **end** the execution once the end command is executed


# 1) the program is executed in a sequential manner (from line to line)
# 2) The program should have 26 variables, each having the value 0
## at the start of program
# 2a) the notation [variable] refers to these variables
# 3) the notation [value] refers to the value stored in a
#  variable or an interger number directly typed in.
# 4) the notation [location] refers to any name of a location which could
## lie in the range of a-z and or numbers 0 to  9. Two locations cannot have
# the same name
# 5) the notation [condition] refers to the following expression format:
## [value] [comparision] [value] where comparision could be any of the
## following: "==, !=, <, <= and >="



# 1) you have to write a function called run(program), which takes in a list
# as its argument ( this list would contain all the commands)
# 2) the function should return a new list, which contains the result of the
# PRINT commands executed during the program's run

# assume that the function would be given the programs that are in the
# order/format


# 1 point for : basic commands working: PRINT, MOV, ADD, SUB, MUL, END
# 1 more point for:  rest of the commands working: JUMP, IF


import string

def run(program: list):
    # initializing the variables to value zero using a dictionary
    variables = {}
    uppercase_letters = string.ascii_uppercase
    comparision_operators = ["==", "<=", ">=", ">", "<", "!="]
    # initializing the list that would be returned by this function
    result_list = []
    for letter in uppercase_letters:
        variables[letter] = 0
    
    for command in program:
        command_parts = command.split(" ")
        if command_parts[0] == "MOV":
            if command_parts[2] not in uppercase_letters:
                variables[command_parts[1]] = int(command_parts[2])
            elif command_parts[2] in uppercase_letters:
                variables[command_parts[1]] = variables[command_parts[2]]
            

        elif command_parts[0] == "PRINT":
            result_list.append(variables[command_parts[1]])

        elif command_parts[0] == "ADD" :
            if command_parts[2] not in uppercase_letters:
                command_parts[2] = int(command_parts[2])
            if isinstance(command_parts[2], int):
                variables[command_parts[1]] = variables[command_parts[1]] + command_parts[2]
            elif command_parts[2] in variables:
                variables[command_parts[1]] = variables[command_parts[1]] + variables[command_parts[2]]
        
        elif command_parts[0] == "SUB" :
            if command_parts[2] not in uppercase_letters:
                command_parts[2] = int(command_parts[2])
            if isinstance(command_parts[2], int):
                variables[command_parts[1]] = variables[command_parts[1]] - command_parts[2]
            elif command_parts[2] in variables:
                variables[command_parts[1]] = variables[command_parts[1]] - variables[command_parts[2]]
        
        elif command_parts[0] == "MUL" :
            if command_parts[2] not in uppercase_letters:
                command_parts[2] = int(command_parts[2])
            if isinstance(command_parts[2], int):
                variables[command_parts[1]] = variables[command_parts[1]] * command_parts[2]
            elif command_parts[2] in variables:
                variables[command_parts[1]] = variables[command_parts[1]] * variables[command_parts[2]]

        elif command_parts[0].islower():
            continue
        elif command_parts[0] == "IF":
            if command_parts[2] in comparision_operators:
                comparison(command_parts[1], command_parts[2], command_parts[3])
                if comparison:
                    jump()

        elif command_parts[0] == "END":
            break
    return result_list

def comparison(value1 , comparision_operator, value2):
    global variables 
    value1 = detect_val(value1, variables)
    value2 = detect_val(value2, variables)
    if comparision_operator == "<=":
        if value1 <= value2:
            return True
        return False
    elif comparision_operator == ">=":
        if value1 >= value2:
            return True
        return False
    elif comparision_operator == "==":
        if value1 == value2:
            return True
        return False
    elif comparision_operator  == ">":
        if value1 > value2:
            return True
        return False
    elif comparision_operator == "<":
        if value1 < value2:
            return True
        return False
    elif comparision_operator == "!=":
        if value1 !=  value2:
            return True
        return False
def detect_val(value, suitable_val_collection):

    if value in suitable_val_collection:
        return suitable_val_collection[value]
    elif value not in suitable_val_collection:
        return int(value)
def jump(jump_here: str):
    to_jump_to_index = program.index(jump_here)
    program[to_jump_to_index: ]

if __name__ == "__main__":
    program = []
    program.append("MOV A 10")
    program.append("PRINT A")
    program.append("MOV B A")
    program.append("SUB B 8")
    program.append("PRINT B")
    program.append("SUB A B")
    program.append("PRINT A")
    
    result = run(program)
    print(result)

    # the output would be:
    # [1, 10, 2, 9, 3, 8, 4, 7, 5, 6]

def add(n1,n2):
    return n1 + n2
def sub(n1,n2):
    return n1 - n2
def multiply(n1,n2):
    return n1 * n2
def divide(n1,n2):
    return n1 / n2



operations = {"+": add, "-": sub, "*": multiply, "/": divide}
def calculator():
    continous = True
    f_number = float(input("what is the first number you wish to calculate\n"))
    while continous:
        pick_operation = input(operations.keys())
        n_number = float(input("what is the next number you wish to calculate\n"))
        operation_func = operations[pick_operation]
        result= operation_func(f_number, n_number)
        print(f"{f_number} + {n_number} = {result}")
        next_step = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation\n").lower()
        if next_step == "y":
            f_number = result
        else:
            continous = False
            print("\n" * 20)
            calculator()

calculator()
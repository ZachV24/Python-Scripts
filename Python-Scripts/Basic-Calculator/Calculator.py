import art
print(art.logo)

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations_dict = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}


def calculator():
    continue_playing = True
    keep_result = "no"
    while continue_playing:
        if keep_result == "no":
            first_number = float(input("Enter the first number: "))

        math_operation = input("+\n-\n*\n/\nPick an operation: ")
        second_number = float(input("Enter the second number: "))
        operation = operations_dict[math_operation](first_number, second_number)

        print(f"{first_number} {math_operation} {second_number} = {operation}")
        keep_result = input("\nWould you like to continue with the previous result? (yes/no): ")
        if keep_result == "yes":
            first_number = operation
        else:
            calculator()

calculator()
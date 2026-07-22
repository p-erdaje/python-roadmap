#01 - Calculator

def get_menu_choice(): #display menu and get user choice
    print("\n==== Calculator ====\n")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit\n")

    user_input = input("Choose an option: ").strip()
    choice = int(user_input)
    
    return choice

def get_numbers(): #get user input numbers 
    num1 = float(input("\nEnter first number: ").strip())
    num2 = float(input("Enter second number: ").strip())

    return num1, num2

def add(num1, num2): #addition
    result = num1 + num2
    return result

def subtract(num1, num2): #subtraction
    result = num1 - num2
    return result

def multiply(num1, num2): #multiplication
    result = num1 * num2
    return result

def divide(num1, num2): #division
    if num2 == 0:
        return None

    result = num1 / num2
    return result

def format_result(result): #format the output
    result = round(result, 2)
    
    if result % 1 == 0:
        result = int(result)

    return f"\nResult: {result}"

operations = {
    1: add,
    2: subtract,
    3: multiply,
    4: divide
}

def main():
    while True:
        choice = get_menu_choice()
    
        if choice == 5:
            print("\nExiting calculator...")
            break

        operation = operations.get(choice)

        if operation:
            num1, num2 = get_numbers()
            result = operation(num1, num2)

            if result is None:
                print("\nCannot divide by zero")
            else:
                print(format_result(result))
        else:
            print("\nInvalid option.")
            
main()

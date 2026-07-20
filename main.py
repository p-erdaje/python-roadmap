#01 - Calculator

print("\n==== Calculator ====\n")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Exit\n")

user_input = input("Choose an option: ").strip()
choice = int(user_input)

if choice == 1:
    num1 = float(input("\nEnter first number: ").strip())
    num2 = float(input("Enter second number: ").strip())

    result = num1 + num2

    if result % 1 == 0:
        result = int(result)

    print(f"\nResult: {result}")
    
elif choice == 2:
    num1 = float(input("\nEnter first number: ").strip())
    num2 = float(input("Enter second number: ").strip())

    result = num1 - num2

    if result % 1 == 0:
        result = int(result)

    print(f"\nResult: {result}")
    
elif choice == 3:
    num1 = float(input("\nEnter first number: ").strip())
    num2 = float(input("Enter second number: ").strip())

    result = num1 * num2

    if result % 1 == 0:
        result = int(result)

    print(f"\nResult: {result}")
    
elif choice == 4:
    num1 = float(input("\nEnter first number: ").strip())
    num2 = float(input("Enter second number: ").strip())
    
    while num2 == 0:
            print("Cannot divide by zero")
            num2 = float(input("Enter second number: ").strip())
             
    result = num1 / num2

    if result % 1 == 0:
        result = int(result)

    print(f"\nResult: {result}")
    
elif choice == 5:
    print("\nExiting calculator...")
else:
    print("\nInvalid option.")
    
      
          

def working_out():
    try:
        num1 = float(input("Enter a number! "))
        operator = input("Enter an operator\n (+ - x ÷) ").lower()
        num2 = float(input("Enter a second number! "))
    except ValueError:
        print("This is not a valid integer!")
    try:
        if operator == "+" or operator == "plus" or operator == "add" or operator == "sum":
            print(num1 + num2)
        elif operator == "-" or operator == "takeaway" or operator == "minus":
            print(num1 - num2)
        elif operator == "x" or operator == "multiplied by" or operator == "multiply" or operator == "times" or operator == "product" or operator == "product of" or operator == "*" or operator == "astric":
            print(num1*num2)
        elif operator == "÷" or operator == "divided by" or operator == "/" or operator == "slash" or operator == "divide":
            print(num1/num2)
    except ZeroDivisionError:
        print("You cannot divide a number by 0!")
    
    try_again = input("Do you want to try the calculator again? ").lower()
    
    if try_again == "yes":
        working_out()
    else:
        print("Goodbye!")

working_out()
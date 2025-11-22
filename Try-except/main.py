try:
    number = int(input("Enter a number to divide by 10! "))
    answer = 10/number

    print(answer)
except ZeroDivisionError:
    print("You cannot divide a number by 0!")

except ValueError:
    print("You have to enter a number!")
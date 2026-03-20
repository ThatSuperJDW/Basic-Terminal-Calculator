import math

def main():
    print("What kind of calculation do you need to do today?")
    calculation = int(input("Enter 1 for Addition | 2 for Subtraction | 3 for Multiplication | 4 for Division | 5 for Square Root\nEnter Here: ").strip())
    if calculation == 1:
        addition()
    elif calculation == 2:
        subtraction()
    elif calculation == 3:
        multiplication()
    elif calculation == 4:
        division()
    elif calculation == 5:
        square_root()
    else:
        print("Put a valid number")

def new_calculation():
    new = input("Would you like to perform another calculation? (yes/no): ").strip()
    if new.lower() == "yes":
        main()
    elif new.lower() == "no":
        print("Thanks for using Calculator")

def addition():
    number1 = float(input("1st Number: ").strip())
    number2 = float(input("2nd Number: ").strip())
    add_answer = number1 + number2
    print(f"{number1} plus {number2} = {add_answer}")
    new_calculation()

def subtraction():
    number1 = float(input("1st Number: ").strip())
    number2 = float(input("2nd Number: ").strip())
    sub_answer = number1 - number2
    print(f"{number1} minus {number2} = {sub_answer}")
    new_calculation()

def multiplication():
    number1 = float(input("1st Number: ").strip())
    number2 = float(input("2nd Number: ").strip())
    mult_answer = number1 * number2
    print(f"{number1} multiplied by {number2} = {mult_answer}")
    new_calculation()

def division():
    number1 = float(input("1st Number: ").strip())
    number2 = float(input("2nd Number: ").strip())
    div_answer = number1 / number2
    print(f"{number1} divided by {number2} = {div_answer}")
    new_calculation()

def square_root():
    number = float(input("Number: "))
    sqr_answer = math.sqrt(number)
    print(f"Square root of {number} is: {sqr_answer}")
    new_calculation()




main()


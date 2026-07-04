# python calculator

operator = input("Enter the operator(*,-,+,/): ")
num1 = float(input("Enter the 1st number: "))
num2 = float(input("Enter the 2nd number: "))

if operator == "+":
    print(round(num1+num2,3))
elif operator == "-":
    print(round(num1 - num2,3))
elif operator == "*":
    print(round(num1 * num2,3))
elif operator == "/":
    print(round(num1/num2,3))
else:
    print(f"don't you understand what an operator is? common man {operator} looks like a operator to you?")
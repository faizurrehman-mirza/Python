"""
conditional expression - A one-line for the if-else statement(ternary operator)

Print or assign one of two values based on a condition
x if condition else y
"""
# positive or negative number 
num = 5

print("Positive" if num > 0 else "Negative")

# odd or even number
num = 6

result = "EVEN" if num % 2 == 0 else "ODD"
print(result)

#max and min number
a=4 
b=6

max_num = a if a>b else b
min_num = a if a<b else b
print(max_num)
print(min_num)

#age condition

age =13

result = "ADULT" if age>18 else "CHILD"
print(result)

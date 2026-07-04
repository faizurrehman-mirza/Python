'''
Exercise 2 Shopping Cart Program
'''

item = input("What item would you like to buy:")
price = int(input("What's the price?:"))
quantity = int(input("How many whould you like:"))

print(f"You have bought {quantity} x {item}'s")
print(f"Your total is:₹{price*quantity}")

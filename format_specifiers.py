"""
format specifiers - {value.flags} format a value based on what flags are inserted

.(number)f - round to that many decimal places (fixed point)
:(number) - allocate that many spaces
:03 - allocate and zero pad that many spaces
:< - left justify
:> - right justify
:^ - center align
:+ - use a plus sign to indicate positive value
:= - place sign to leftmost position
:  - insert a space before positive numbers
:, - comma seprator
"""

price1 = 38765.3456
price2 = -56.76
price3 = 12.87


print(f"price 1 is ₹{price1:.3f}")
print(f"price 2 is ₹{price2:.3f}")
print(f"price 3 is ₹{price3:.3f}")

print(f"price 1 is ₹{price1:10}")
print(f"price 2 is ₹{price2:10}")
print(f"price 3 is ₹{price3:10}")

print(f"price 1 is ₹{price1:010}")
print(f"price 2 is ₹{price2:010}")
print(f"price 3 is ₹{price3:010}")

print(f"price 1 is ₹{price1:<10}")
print(f"price 2 is ₹{price2:<10}")
print(f"price 3 is ₹{price3:<10}")

print(f"price 1 is ₹{price1:>10}")
print(f"price 2 is ₹{price2:>10}")
print(f"price 3 is ₹{price3:>10}")

print(f"price 1 is ₹{price1:^10}")
print(f"price 2 is ₹{price2:^10}")
print(f"price 3 is ₹{price3:^10}")

print(f"price 1 is ₹{price1:+}")
print(f"price 2 is ₹{price2:+}")
print(f"price 3 is ₹{price3:+}")

print(f"price 1 is ₹{price1: }")
print(f"price 2 is ₹{price2: }")
print(f"price 3 is ₹{price3: }")

print(f"price 1 is ₹{price1:,}")
print(f"price 2 is ₹{price2:,}")
print(f"price 3 is ₹{price3:,}")


# python weight converter

weight = float(input("Enter the weight: "))
unit = input("Enter the unit (K/L): ")

if unit == "k" or "k":
    weight *= 2.205
    unit = "Lbs"
elif unit == "L" or "l":
    weight *= 2.205
    unit = "Kg"
else:
    print(f"{unit} is not valid")

print(f"your weight is :{round(weight,3)} {unit}")

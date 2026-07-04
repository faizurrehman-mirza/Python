"""
logical operator - evaluate multiple conditions(or, and, not)

or - at least one conditon must be True

and - both conditions must be True

not - inverts the condition ( not False, not True)
"""

temp = 35
is_sunny = True

if temp >= 30 and is_sunny:
    print("it's hot outside🥵")
    print("and also sunny🌞")
elif temp <= 30 and is_sunny:
    print("it's cold outside🥶")
    print("and also sunny🌞")
elif temp >= 30 and not is_sunny:
    print("it's hot outside🥵")
    print("and also cloudy☁️")
elif temp <= 30 and not is_sunny:
    print("it's cold outside🥶")
    print("and also cloudy☁️")
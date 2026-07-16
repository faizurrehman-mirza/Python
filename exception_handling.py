'''
exception - An event that interrupts the flow of a program
            (zeroDivisionError, TypeError, ValueError)
            1.try, 2.except, 3.finally
'''


try:
    number = int(input("Enter a number: "))
    print(f"{1/number:.2f}")
except ZeroDivisionError:
    print("You can't divide by zero IDIOT!")
except ValueError:
    print("Enter only number please!")
# to catch oll exceptions
except Exception:
    print("Something went wrong!")
# now usign finally
finally:
    print("Do some cleanup here")

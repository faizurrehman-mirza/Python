'''
*args - allows you to pass multiple non-key arguments
**kwargs - allow you to pass multiple keyword-arguments
            * unpacking operator
            1.positional, 2. DEFAULT, 3. keyword, 4. arbitrary
'''
# args type is tuple
def add(*args):
    total =0
    for arg in args:
        total += arg
    return total

print(add(1,2,3))

def print_address(**kwargs):
    for value in kwargs.values():
        print(value)

print_address(street ="karvenagar" ,city ="pune", state ="maharashtra")

def shipping_label(*args,**kwargs):
    for arg in args:
        print(arg,end = " ")
    print()
    for value in kwargs.values():
        print(value,end = " ")

shipping_label("dr.","faiz","mirza",
               street ="karvenagar" ,
               city ="pune", 
               state ="maharashtra")
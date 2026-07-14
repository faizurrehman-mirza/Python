"""
Match-case statement(switch): An alternative to using many'elif'statements
                              Execute some code if a value matches a 'case'
                              Benefits: cleaner and syntax is more readable
"""


def day_in_week(day):
    match day:
        case 1:
            return "it's Sunday"
        case 2:
            return "it's Monday"
        case 3:
            return "it's Tuesday"
        case 4:
            return "it's Wednesday"
        case 5:
            return "it's Thursday"
        case 6:
            return "it's Friday"
        case 7:
            return "it's Saturday"
        case _:
            return "Not a valid day"
        
print(day_in_week(2))

# def is_weekend(day):
#     match day:
#         case "Sunday":
#             return True
#         case "Monday":
#             return False
#         case "Tuesday":
#             return False
#         case "Wednesday":
#             return False
#         case "Thursday":
#             return False
#         case "Friday":
#             return False
#         case "Saturday":
#             return True
#         case _:
#             return False
        
# print(is_weekend("Sunday"))

'''
other way to write the is_weekend() using or '|' operator
'''

def is_weekend(day):
    match day:
        case "Sunday" | "Saturday":
            return True
        case "Monday" | "Tuesday" | "Wednesday" |"Thursday" | "Friday":
            return False
        case _:
            return False
        
print(is_weekend("Sunday"))
'''
multithreading - Used to perform multiple tasks concurrently (multitasking)
                 Good for I/O bound tasks like reading files or fetching data from APIs
                 threadin.Thread(target= my_function)
'''

import threading
import time

def walk_dog(first,last):
    time.sleep(4)
    print(f"You finish walking the {first} {last}")

def take_out_trash():
    time.sleep(3)
    print("the trash has been taken out")

def get_mail():
    time.sleep(2)
    print("you get the mail")


chore1 = threading.Thread(target = walk_dog, args = ("scooby", "dew",))
chore1.start()

chore2 = threading.Thread(target = take_out_trash)
chore2.start()

chore3 = threading.Thread(target = get_mail)
chore3.start()

chore1.join()
chore2.join()
chore3.join()


print("ALL CHORES ARE COMPLETE")
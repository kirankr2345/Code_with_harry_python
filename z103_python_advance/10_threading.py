# from threading import *
# from time import sleep

# class Hello(Thread):

#     def run(self):
#         for _ in range(5):
#             print('helllo')
#             sleep(1)

# class Hi(Thread):

#     def run(self):
#         for _ in range(5):
#             print('hii')
#             sleep(1)

# t1 = Hello()
# t2 = Hi()


# t1.start()   #only execute the function by name is 'run' also can call as start
# t2.start()

import threading
import time
 
def print_num():
    for i in range(1,5):
        time.sleep(1)
        print(i)

def print_letters():
    for i in ['a','b','c','d','e']:
        time.sleep(1)
        print(i)

thread1 = threading.Thread(target=print_num)
thread2 = threading.Thread(target=print_letters)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print('both the method are executed succesfully')



# import threading

# def task():
#     print("Task is running")

# thread = threading.Thread(target=task)

# thread.start()
# thread.join()

# print("Finished")



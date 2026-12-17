#What is multithreading? Explain thread creation in Python with a suitable example.

import threading

def display1():
    for i in range(1, 6):
        print("Thread 1:", i)

def display2():
    for i in range(1, 6):
        print("Thread 2:", i)

t1 = threading.Thread(target=display1)
t2 = threading.Thread(target=display2)

t1.start()
t2.start()

t1.join()
t2.join()

print("Both threads completed")


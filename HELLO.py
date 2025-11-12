import threading
import time

def print_hello():
    while True:
        print("Hello world")
        time.sleep(1)

def print_how_are_you():
    while True:
        print("How Are You")
        time.sleep(2)
thread1 = threading.Thread(target=print_hello)
thread2 = threading.Thread(target=print_how_are_you)
thread1.start()
thread2.start()

import threading
import time

def print_numbers():
    for i in range(5):
        print(i)
        time.sleep(0.2)

def print_letters():
    s="ABCDE"
    for i in s:
        print(i)
        time.sleep(0.2)


def main():
    t1=threading.Thread(target=print_numbers)
    t2=threading.Thread(target=print_letters)

    start_time=time.perf_counter()
    print_numbers()
    print_letters()

    # t1.start()
    # t2.start()
    # t1.join()
    # t2.join()
    end_time=time.perf_counter()
    print("Time taken:" ,end_time-start_time)

if __name__=="__main__":
    main()
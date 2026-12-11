import threading
import time

counter=0
lock=threading.Lock()
def increment():
    global counter
    

    for i in range(1000):
        with lock:
            temp=counter
            time.sleep(0.0001)
            counter=temp+1

def main():
    t1=threading.Thread(target=increment)
    t2=threading.Thread(target=increment)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print(counter)

if __name__=="__main__":
    main()
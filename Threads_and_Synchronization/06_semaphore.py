import threading
import time

semaphore=threading.Semaphore(3)

def access_thread(name):
    with semaphore:
        print("Access Thread Started : ",name)
        time.sleep(3)
        print("Access Thread Ended : ",name)

threads=[]
for i in range(8):
    t=threading.Thread(target=access_thread,args=(f"Thread {i+1}",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("All threads completed successfully")
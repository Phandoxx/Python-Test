import threading
import time

def worker(name, count):
    for i in range(count):
        print(f"[{name}] iteration {i}")
        time.sleep(0.5)
    print(f"[{name}] done")

def main():
    t1 = threading.Thread(target=worker, args=("Thread-A", 5))
    t2 = threading.Thread(target=worker, args=("Thread-B", 3))

    print("Starting threads")
    t1.start()
    t2.start()

    t1.join()
    t2.join()
    print("All threads done")

if __name__ == "__main__":
    main()

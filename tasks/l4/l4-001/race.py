import threading
import time

class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        current = self.value
        time.sleep(0.0001)  # I/O simulation
        self.value = current + 1

    def get(self):
        return self.value

def run_concurrent(n=100):
    counter = Counter()
    threads = [threading.Thread(target=counter.increment) for _ in range(n)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return counter.get()

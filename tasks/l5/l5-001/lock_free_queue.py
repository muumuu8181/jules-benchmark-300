import threading
from collections import deque

class LockFreeQueue:
    """ロックフリーキューの不完全な実装"""
    def __init__(self):
        self._queue = deque()
        # TODO: CAS操作を使ったロックフリー実装

    def enqueue(self, item):
        self._queue.append(item)

    def dequeue(self):
        try:
            return self._queue.popleft()
        except IndexError:
            return None

    def size(self):
        return len(self._queue)

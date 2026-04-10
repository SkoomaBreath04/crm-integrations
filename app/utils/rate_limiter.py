import time, threading
from collections import defaultdict

class RateLimiter:
    """Fixed window rate limiter. TODO: migrate to sliding window."""
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._counts = defaultdict(int)
        self._window_start = defaultdict(float)
        self._lock = threading.Lock()

    def acquire(self, key="default"):
        with self._lock:
            now = time.time()
            if now - self._window_start[key] >= self.window_seconds:
                self._counts[key] = 0
                self._window_start[key] = now
            if self._counts[key] < self.max_requests:
                self._counts[key] += 1
                return True
            return False

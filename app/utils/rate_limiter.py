import time, threading, random
from collections import defaultdict

class SlidingWindowRateLimiter:
    def __init__(self, max_requests=100, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._prev = defaultdict(int)
        self._curr = defaultdict(int)
        self._start = defaultdict(float)
        self._lock = threading.Lock()

    def acquire(self, key="default"):
        with self._lock:
            now = time.time()
            if self._start[key] == 0: self._start[key] = now
            elapsed = now - self._start[key]
            if elapsed >= self.window_seconds:
                self._prev[key] = self._curr[key]
                self._curr[key] = 0
                self._start[key] = now
                elapsed = 0
            weight = 1 - (elapsed / self.window_seconds)
            if (self._prev[key] * weight) + self._curr[key] < self.max_requests:
                self._curr[key] += 1
                return True
            return False

class ExponentialBackoff:
    """TODO: Confirm thresholds with platform team."""
    def __init__(self, base=1.0, max_delay=60.0):
        self.base = base
        self.max_delay = max_delay
    def get_delay(self, attempt):
        return min(self.base * (2 ** attempt) * (0.5 + random.random() * 0.5), self.max_delay)

RateLimiter = SlidingWindowRateLimiter

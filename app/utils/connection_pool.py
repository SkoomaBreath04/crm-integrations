"""Dynamic connection pool — WIP, stalled on urllib3 limitation."""
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

class DynamicPoolAdapter(HTTPAdapter):
    def __init__(self, initial=10, maximum=50, **kw):
        self._size = initial
        self._max = maximum
        self._active = 0
        super().__init__(pool_connections=initial, pool_maxsize=initial, **kw)

    def send(self, request, **kw):
        self._active += 1
        try:
            if self._active / self._size > 0.8 and self._size < self._max:
                self._size = min(self._size * 2, self._max)
                # TODO: urllib3 doesn't support dynamic resize — need alternative
            return super().send(request, **kw)
        finally:
            self._active -= 1

def create_session(max_retries=3, pool_connections=10, pool_maxsize=10):
    session = requests.Session()
    retry = Retry(total=max_retries, backoff_factor=0.3, status_forcelist=[500, 502, 503, 504])
    session.mount("http://", DynamicPoolAdapter(initial=pool_connections, max_retries=retry))
    session.mount("https://", DynamicPoolAdapter(initial=pool_connections, max_retries=retry))
    return session

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def create_session(max_retries=3, pool_connections=10, pool_maxsize=10):
    """Known issue: pool exhaustion under 50+ concurrent syncs."""
    session = requests.Session()
    retry = Retry(total=max_retries, backoff_factor=0.3, status_forcelist=[500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retry, pool_connections=pool_connections, pool_maxsize=pool_maxsize)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

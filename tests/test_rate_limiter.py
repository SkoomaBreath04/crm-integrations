from app.utils.rate_limiter import RateLimiter

def test_within_limit():
    rl = RateLimiter(max_requests=5, window_seconds=60)
    for _ in range(5): assert rl.acquire("t") is True

def test_exceeds_limit():
    rl = RateLimiter(max_requests=2, window_seconds=60)
    assert rl.acquire("t") is True
    assert rl.acquire("t") is True
    assert rl.acquire("t") is False

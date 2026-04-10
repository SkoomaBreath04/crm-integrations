"""Webhook delivery with retry queue and dead letter support."""
import time, json, logging, requests
from datetime import datetime, timezone
logger = logging.getLogger(__name__)
RETRY_INTERVALS = [30, 120, 600, 3600, 21600]

class WebhookDeliveryResult:
    def __init__(self, success, status_code=0, error=""):
        self.success = success
        self.status_code = status_code
        self.error = error

def deliver_webhook(url, payload, timeout=10):
    try:
        resp = requests.post(url, json=payload, timeout=timeout,
            headers={"Content-Type": "application/json", "X-Webhook-Timestamp": datetime.now(timezone.utc).isoformat()})
        return WebhookDeliveryResult(resp.status_code < 400, resp.status_code)
    except requests.Timeout:
        return WebhookDeliveryResult(False, error="timeout")
    except requests.RequestException as e:
        return WebhookDeliveryResult(False, error=str(e))

def enqueue_retry(redis_client, event, attempt):
    if attempt >= len(RETRY_INTERVALS):
        redis_client.lpush("webhooks:dead_letter", json.dumps({**event,
            "dead_lettered_at": datetime.now(timezone.utc).isoformat()}))
        return
    redis_client.zadd("webhooks:retry_queue",
        {json.dumps({**event, "attempt": attempt + 1}): time.time() + RETRY_INTERVALS[attempt]})

def process_retry_queue(redis_client):
    for item in redis_client.zrangebyscore("webhooks:retry_queue", 0, time.time(), start=0, num=10):
        redis_client.zrem("webhooks:retry_queue", item)
        event = json.loads(item)
        result = deliver_webhook(event["url"], event["payload"])
        if not result.success:
            enqueue_retry(redis_client, event, event.get("attempt", 0))

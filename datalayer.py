import os
import redis
from dotenv import load_dotenv

load_dotenv()

redis_host = os.getenv("REDIS_HOST", "localhost")
redis_port = int(os.getenv("REDIS_PORT", 6379))

r = redis.Redis(
    host=redis_host,
    port=redis_port,
    decode_responses=True
)

def get_from_redis(key):
    try:
        return r.get(key)
    except Exception as e:
        print("Redis get error:", e)
        return None

def save_to_redis(key, value):
    try:
        r.setex(key, 300, value)
    except Exception as e:
        print("Redis set error:", e)

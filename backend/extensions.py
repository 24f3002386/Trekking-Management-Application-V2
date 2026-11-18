import redis
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
import config

db = SQLAlchemy()
jwt = JWTManager()


redis_client = redis.Redis.from_url(config.REDIS_URL, decode_responses=True)
CACHE_TTL = 60  # seconds


def clear_trek_cache():
    """Remove all cached trek listings after a trek or booking changes."""
    try:
        for key in redis_client.scan_iter('treks:*'):
            redis_client.delete(key)
    except redis.RedisError:
        pass  

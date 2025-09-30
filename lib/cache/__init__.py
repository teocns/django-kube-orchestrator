from .redis import redis_client


class Cache:
    """A cache that relies on redis. Stores key-value data"""
    def __init__(self, redis_client):
        self.redis_client = redis_client

    def get(self, key):
        """Get a value from the cache"""
        return self.redis_client.get(key)

    def set(self, key, value, timeout=None):
        """Set a value in the cache"""
        self.redis_client.set(key, value, timeout)

    def delete(self, key):
        """Delete a value from the cache"""
        self.redis_client.delete(key)

    def get_or_set(self, key, default, timeout=None):
        """Get a value from the cache, or set it if it doesn't exist"""
        value = self.get(key)
        if value is None:
            value = default() if callable(default) else default


cache = Cache(redis_client)

__all__ = ["cache"]
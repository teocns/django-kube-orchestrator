
import time

"""
A Redis lock to perform atomic operations on kubernetes resources
Locks are applied per-resource
"""


from lib.cache.redis import redis_client

class KubernetesResourceLock:


    _blocking: bool = True

    def __init__(
        self,
        name: str,
        namespace: str,
        timeout: int = 120,
        blocking = True,
    ):
        self.name = name
        self.namespace = namespace
        self.timeout = timeout
        self._blocking = blocking

    _lock = None

    @property
    def lock(self):
        if not self._lock:
            self._lock = redis_client.lock(
                f"{self.namespace}/{self.name}", timeout=self.timeout
            )
        return self._lock

    def acquire(self,blocking=None) -> bool:
        """Acquire the lock"""
        _block = blocking if blocking is not None else self._blocking
        return self.lock.acquire(blocking=_block)



    def release(self):
        """Release the lock"""
        if self.lock:
            self.lock.release()

    def __enter__(self) -> "KubernetesResourceLock":
        """Acquire the lock"""
        
        while not self.acquire():
            time.sleep(self.sleep)
        return self

    def __exit__(self, *args):
        """Release the lock"""
        if self.lock:
            self.lock.release()

    def __repr__(self):
        return f"Lock(name={self.name}, namespace={self.namespace})"

    def __str__(self):
        return self.__repr__()
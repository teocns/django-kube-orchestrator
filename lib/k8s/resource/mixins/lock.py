

from ..interface import IResource
from lib.k8s.utils.lock import KubernetesResourceLock

class LockProviderMixIn(IResource):
    """
    A MixIn that provides locking functionality for a resource.


    Usage:


    ```
    class MyResource(LockProviderMixIn, IResource):
        ...

    res = MyResource(...)

    with res.lock:
        ...

    res.lock.acquire()
    res.lock.release()

    ```

    """
    

    def __init__(self, *args, **kwargs) -> None:
        #breakpoint()
        self._lock = KubernetesResourceLock(self.name, self.namespace)
        #super().__init__(*args, **kwargs)


    @property
    def lock(self):
        return self._lock


        
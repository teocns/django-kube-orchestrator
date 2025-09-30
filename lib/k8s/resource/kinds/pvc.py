from lib.k8s.client import client
from ..resource import Resource


class PersistentVolumeClaim(
    Resource,
):

    kind: str = "PersistentVolumeClaim"
    body: client.V1PersistentVolumeClaim


    def __init__(self, name=None, namespace=None, body:client.V1PersistentVolumeClaim =None, **kwargs) -> None:
        super().__init__(body=body, name=name, namespace=namespace, **kwargs)


    

    def wait_for_bound(self, timeout=60):
        """
        Wait for the PersistentVolumeClaim to be bound to a PersistentVolume
        """
        self.wait_for_status("Bound", timeout=timeout)


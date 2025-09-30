from kubernetes.stream import stream
from lib.k8s.client import client, v1_core
from ..resource import Resource



import logging


log = logging.getLogger(__name__)


class Job(
    Resource,
):

    kind: str = "Job"
    body: client.V1Job


    def __init__(self, name=None, namespace='default', body:client.V1Job =None, **kwargs) -> None:
        super().__init__(body=body, name=name, namespace=namespace, **kwargs)


    
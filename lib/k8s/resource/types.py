from lib.k8s.client import client


from typing import Union


ResourceBody = Union[
    client.V1Ingress, client.V1Namespace, client.V1Service, client.V1Pod
]



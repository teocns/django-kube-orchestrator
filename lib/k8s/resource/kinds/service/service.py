from lib.k8s import client

from lib.k8s.resource import Resource

class Service(Resource):

    body: client.client.V1Service
    kind = 'Service'

    def __init__(self, name: str = None, namespace: str = None, **kwargs) -> None:
        super().__init__(name=name,namespace=namespace, **kwargs)
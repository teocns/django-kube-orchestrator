from lib.k8s.client import client
from ..resource import Resource

class Namespace(Resource):
    kind = "Namespace"
    _body: client.V1Namespace

    def __init__(self, name=None, body: client.V1Namespace=None,**kwargs):
        return super().__init__(name=name, body=body)

    def default_body(self):
        return client.V1Namespace(
            api_version="v1",
            kind="Namespace",
            metadata=client.V1ObjectMeta(name=self.name),
        )


    # @property
    # def body(self):
#     if not self._body:
    #         return client.V1Namespace(
    #             api_version="v1",
    #             kind="Namespace",
    #             metadata=client.V1ObjectMeta(name=self.name),
    #         )


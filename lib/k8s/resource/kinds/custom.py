from lib.k8s.client import client
from ..resource import Resource


class Custom(
    Resource,
):

    kind: str
    body: dict

    group: str
    plural: str
    apiver: str
    


    def __init__(
        self,
        *,
        namespace: str,
        name: str,
        kind: str,
        group: str,
        apiver: str,
        plural: str,
        body: dict,
        **kwargs
    ):
        self.group = group
        self.apiver = apiver
        self.plural = plural
        super().__init__(namespace = namespace,name = name,body = body,kind = kind)
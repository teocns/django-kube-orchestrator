from typing import overload
from lib.k8s.client import client
from lib.k8s.resource.operation.handler.adapters.patch.entry import (
    PatchOperationEntryDict,
)
from ..resource import Resource


class Ingress(Resource):
    kind: str = "Ingress"
    body: client.V1Ingress

    def __init__(self, name, namespace='default', body: client.V1Ingress = None, **kwargs) -> None:
        super().__init__(name=name, namespace=namespace, body=body)

    def add_path(self, path: str, service: str, port: int, path_type: str = "Prefix"):
        """
        Adds a path to the ingress
        """
        with self.lock:
            return self.patch(
                PatchOperationEntryDict(**{
                    "op": "add",
                    "path": "/spec/rules/0/http/paths/-",
                    "value": {
                        "path": path,
                        "pathType": path_type,
                        "backend": {
                            "service": {
                                "name": service,
                                "port": {"number": port},
                            }
                        },
                    },
                    "identifier": "path",
                }),
            )

    def remove_path(self, index=None,path=None):
        """
        Removes a path from the ingress
        """
        if path is not None:
            with self.lock:
                for i, p in enumerate(self.body.spec.rules[0].http.paths):
                    if p.path == path:
                        index = i
                        break
                if index is None:
                    raise ValueError(f"Path {path} not found")                
        self.patch(
            PatchOperationEntryDict(**{
                "op": "remove",
                "path": f"/spec/rules/0/http/paths/{index}",
            }),
        )

    
    def drain(self):
        """
        Removes all paths from the ingress
        """
        with self.lock:
            while len(self.body.spec.rules[0].http.paths) > 1:
                self.remove_path(0)

        # If the above outputs
        # HTTP response headers: HTTPHeaderDict({'Audit-Id': 'add97e06-8960-43e4-b157-32487daf2b96', 'Cache-Control': 'no-cache, private', 'Content-Type': 'application/json', 'X-Kubernetes-Pf-Flowschema-Uid': 'dc88b27f-530c-4740-a7e6-6a11c5ccac33', 'X-Kubernetes-Pf-Prioritylevel-Uid': 'fa12438f-1f09-4c07-b6d3-de44750fcfe0', 'Date': 'Fri, 23 Dec 2022 00:06:05 GMT', 'Content-Length': '379'})
        # HTTP response body: {"kind":"Status","apiVersion":"v1","metadata":{},"status":"Failure","message":"Ingress.extensions \"bogus-ingress\" is invalid: spec.rules[0].http.paths: Required value","reason":"Invalid","details":{"name":"bogus-ingress","group":"extensions","kind":"Ingress","causes":[{"reason":"FieldValueRequired","message":"Required value","field":"spec.rules[0].http.paths"}]},"code":422}
        # Try this:



    @property
    def paths(self):
        return self.body.spec.rules[0].http.paths
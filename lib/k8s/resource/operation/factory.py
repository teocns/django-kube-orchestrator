from lib.k8s.resource.operation.providers.interface import IResourceOperationProvider
from .providers import *


class OperationsFactory:
    Pod = pod
    Service = service
    Namespace = namespace
    Ingress = ingress
    Custom = custom
    PersistentVolumeClaim = pvc
    Job = job


    @classmethod
    def kind(cls, kind) -> IResourceOperationProvider:
        if not hasattr(cls, kind):
            return cls.Custom
        return getattr(cls, kind)

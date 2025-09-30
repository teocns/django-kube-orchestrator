



from lib.k8s.resource.operation.providers.interface import IResourceOperationProvider
from lib.k8s.resource.operation.operation import ResourceOperation as Operation
from lib.k8s.resource.operation.factory import OperationsFactory as Factory


from lib.k8s.resource.kinds import (
    Ingress,
    Namespace,
    Service,
    Pod,
)

from lib.k8s.resource import Resource

class KubernetesAPI():
    """
    Main operations base for interfacing with Kubernetes

    Usage:
    - With transaction:

    >>> Kubernetes.transaction(
    >>>     Kubernetes.Pod.create(...),
    >>>     Kubernetes.Deployment.create(...)
    >>> )

    - Without transaction:
    >>> Kubernetes.Pod.create(...).execute()

    """

    
    Pod = Pod
    Service = Service
    Ingress = Ingress
    Namespace = Namespace
    Resource = Resource

        

    def factory(self, kind: str) -> IResourceOperationProvider:
        """
        Returns the corresponding Kubernetes resource kind factory
        """
        return Factory.kind(kind)


from typing import TYPE_CHECKING
from backend.models.kubernetes_resource.model import KubernetesResource

if TYPE_CHECKING:
    from lib.k8s.resource import Resource
    from backend.models.container import Container


def create_resource(obj: 'Resource', instance: 'Container', **kwargs): 
    instance.kresources.add(KubernetesResource.objects.create(
        kind=obj.kind,
        name=obj.name,
        namespace=obj.namespace,
        body=obj.body,
        **kwargs
    ))
    return obj
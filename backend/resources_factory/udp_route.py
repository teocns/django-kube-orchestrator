from typing import TYPE_CHECKING
from backend.models.kubernetes_resource import KubernetesResource
from lib.k8s.kubernetes import KubernetesAPI

from django.conf import settings

from lib.k8s.resource.kinds.custom import Custom

if TYPE_CHECKING:
    from backend.models.container import Container

def make_udp_route(
    container: 'Container',
):
    """
    Create a STUNNER UDP Route for the container
    """
    return Custom(
        group="gateway.networking.k8s.io",
        apiver="v1alpha2",
        namespace="stunner",
        plural="udproutes",
        kind='UPDRoute',
        name= container.specs.identifier,
        body={
            'apiVersion': 'gateway.networking.k8s.io/v1alpha2',
            'kind': 'UDPRoute',
            'metadata': {
                'name': container.specs.identifier,
                'namespace': 'stunner',
                'labels': container.specs.tags
            },
            'spec': {
                'parentRefs': [
                    {
                        'name': 'udp-gateway',
                    },
                ],
                'rules': [
                    {
                        'backendRefs': [
                            {
                                'name': f"udp-{container.specs.identifier}",
                                'namespace': settings.APP_CONTAINERS_NAMESPACE
                            },
                        ],
                    },
                ],
            },
        },
    )
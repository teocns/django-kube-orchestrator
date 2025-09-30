from typing import TYPE_CHECKING
from backend.models.kubernetes_resource import KubernetesResource
from lib.k8s.kubernetes import KubernetesAPI

from django.conf import settings

from lib.k8s.resource.kinds import Service

if TYPE_CHECKING:
    from backend.models.container import Container

def make_app_udp_service(container: 'Container'):
    app_name = container.route
    return Service(
        body={
            "apiVersion": "v1",
            "kind": "Service",
            "metadata": {
                "name": f"udp-{container.specs.identifier}",
                "namespace": settings.APP_CONTAINERS_NAMESPACE,
                'labels': container.specs.tags
            },
            "spec": {
                "selector": {"pod": container.specs.identifier},
                "ports":[
                    {
                        "name": f"{container.specs.identifier[:10]}-{i}",
                        "port": 62001 + i,
                        "protocol": "UDP",
                    }
                    for i in range(container.users_count * 2)
                ],
            },
        }
    )

def make_app_tpc_service(container: 'Container'):
    app_name = container.route
    return Service(
        body={
            "apiVersion": "v1",
            "kind": "Service",
            "metadata": {
                "name": container.specs.identifier,
                "namespace": settings.APP_CONTAINERS_NAMESPACE,
                'labels': container.specs.tags
            },
            "spec": {
                "selector": {"pod": container.specs.identifier},
                "ports":[
                    {
                        "name": container.specs.identifier,
                        "port": 8080,
                        "protocol": "TCP",
                    }
                ],
            },
        }
    )

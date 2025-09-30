from typing import TYPE_CHECKING
from backend.models.kubernetes_resource import KubernetesResource
from lib.k8s.kubernetes import KubernetesAPI

from django.conf import settings

from lib.k8s.resource.kinds import Job

if TYPE_CHECKING:
    from backend.models.container import Container

def make_delete_user_data_job(container: 'Container'):
    return Job(
        name=f"delete-{container.specs.identifier}",
        namespace=settings.APP_CONTAINERS_NAMESPACE,
        body={
            "apiVersion": "batch/v1",
            "kind": "Job",
            "metadata": {
                "name": f"delete-{container.specs.identifier}",
                "namespace": settings.APP_CONTAINERS_NAMESPACE,
            },
            "spec": {
                "ttlSecondsAfterFinished": 1,
                "nodeSelector": {
                    "agentpool": "default"
                },
                "template": {
                    "spec": {
                        "containers": [
                            {
                                "name": "delete-user-data",
                                "image": settings.APP_IMAGE_SHA,
                                "command": [
                                    "sh",
                                    "-c",
                                    f"rm -rf /data/{container.specs.identifier}"
                                ],
                                "volumeMounts": [
                                    {
                                        "name": "data",
                                        "mountPath": "/data"
                                    }
                                ]
                            }
                        ],
                        "restartPolicy": "Never",
                        "volumes": [
                            {
                                "name": "data",
                                "persistentVolumeClaim": {
                                    "claimName": "pvc-main",
                                }
                            }
                        ]
                    }
                }
            }

        }
    )
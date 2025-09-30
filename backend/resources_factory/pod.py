from typing import TYPE_CHECKING
from lib.k8s.resource.kinds.pvc import PersistentVolumeClaim
from lib.k8s.kubernetes import KubernetesAPI
from lib.cache import cache
from django.conf import settings



if TYPE_CHECKING:
    from backend.models.container import Container

def random_str(length=8):
    import random
    import string
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def make_app_pod(
    container: 'Container',
    pvc=True
):
    """
    Creates a Pod for a `Container`
    
    Accepts a `PersistentVolumeClaim` which will be mounted to the user session
    """
    stunner_ip = cache.get('ice_servers_ip_address').decode('utf-8')

    body = {
        "apiVersion": "v1",
        "kind": "Pod",
        "metadata": {
            "name": container.specs.identifier,
            "namespace": settings.APP_CONTAINERS_NAMESPACE,
            "labels": {**container.specs.tags, "pod": container.specs.identifier, "app": "cobrowser"},
        },
        "spec": {
            
            "containers": [
                {
                    "name": container.specs.identifier,
                    "hostname": container.specs.identifier,
                    "nodeSelector": {
                        "node": "cobrowser"
                    },
                    "image": settings.APP_IMAGE_SHA,
                    "securityContext": {"capabilities": {"add": ["SYS_ADMIN"]}},
                    "env": [
                        {"name": "NEKO_SCREEN", "value": "1920x1080@60"},
                        {"name": "NEKO_PASSWORD", "value": container.specs.neko_user_password},
                        {"name": "NEKO_PASSWORD_ADMIN", "value": container.specs.neko_admin_password},
                        {"name": "NEKO_EPR", "value": "62001-"+str((62001+container.users_count*2)-1)},
                        {"name": "NEKO_ICELITE", "value": "false"},
                        {"name": "NEKO_DEBUG", "value": "1"},
                        {
                            "name": "NEKO_NAT1TO1",
                            "valueFrom": {
                                "fieldRef": {"fieldPath": "status.podIP"}
                            },
                        },
                        {
                            "name": "NEKO_ICESERVERS",
                            "value": '[{"urls": ["turn:%s?transport=udp", "stun:%s"], "username": "user-1", "credential": "pass-1","iceTransportPolicy": "relay"}]' % (
                                stunner_ip, stunner_ip
                            ),
                        },
                    ],
                    "ports": [
                        {"name": 'http', "containerPort": 8080, "protocol": "TCP"},
                        *[
                            {
                                "name": f"udp-{i}",
                                "containerPort": 62001 + i,
                                "protocol": "UDP",
                            }
                            for i in range(container.users_count * 2)
                        ],
                    ],

                    "volumeMounts": [
                        {
                            "name": "chromium-preferences",
                            "mountPath": "/home/neko/.config/chromium/Default/Preferences",
                            "subPath": "Preferences"
                        },
                    ]
                }
            ],
            "volumes": [
                {
                    "name": "chromium-preferences",
                    "configMap": {
                        "name": "chromium-preferences",
                        "items": [
                            {
                                "key": "preferences.json",
                                "path": "Preferences"
                            },
                        ]
                    }
                }
            ]
        },
    }

    # if settings.USER_CONTAINERS_NODE_SELECTOR_KEY:
    #     # Uses a node selector to run the container on a specific node
    #     body['spec']['nodeSelector'] = {
    #         settings.USER_CONTAINERS_NODE_SELECTOR_KEY.split(':')[0]: settings.USER_CONTAINERS_NODE_SELECTOR_KEY.split(':')[1]
    #     }

    # If we are on-prem, we're using a private registry

    body['spec']["imagePullSecrets"] = [{"name": "container-registry"}]



    if pvc:
        if not 'volumes' in body['spec']:
            body['spec']['volumes'] = []

        body['spec']['volumes'].append(
            {
                "name": "pvc",
                "persistentVolumeClaim": {
                    "claimName": 'pvc-main',
                    #"defaultMode": 0o755
                }
            }
        )

        

        if not 'volumeMounts' in  body['spec']['containers'][0]:
            body['spec']['containers'][0]['volumeMounts'] = []

        body['spec']['containers'][0]['volumeMounts'].append(
            {
                "name": "pvc",
                "mountPath": "/home/neko/.config/chromium",
                "subPath": container.specs.identifier
            }
        )


    if container.specs.memory:
        body['spec']['containers'][0]['resources'] = {
            "requests": {
                "memory": container.specs.memory
            },
            "limits": {
                "memory": container.specs.memory
            }
        }

    if container.specs.cpu:
        body['spec']['containers'][0]['resources'] = {
            "requests": {
                "cpu": container.specs.cpu
            },
            "limits": {
                "cpu": container.specs.cpu
            }
        }
        
    return KubernetesAPI.Resource(
        body=body
    )

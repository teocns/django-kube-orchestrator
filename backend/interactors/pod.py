from lib.k8s import KubernetesAPI


def create(
    name: str,
    users_count: int,
    transaction = True,
):

    # Create a container
    return KubernetesAPI.Pod(
        body={
            "apiVersion": "v1",
            "kind": "Pod",
            "metadata": {
                "name": name,
                "labels": {"pod": name, "app": "cobrowser"},
            },
            "spec": {
                "containers": [
                    {
                        "name": name,
                        "image": "m1k1o/neko:google-chrome",
                        "securityContext": {"capabilities": {"add": ["SYS_ADMIN"]}},
                        "env": [
                            {"name": "NEKO_SCREEN", "value": "1280x720@30"},
                            {"name": "NEKO_PASSWORD", "value": "neko"},
                            {"name": "NEKO_PASSWORD_ADMIN", "value": "admin"},
                            {"name": "NEKO_EPR", "value": "62001-"+str(62001+users_count*2)},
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
                                "value": '[{"urls": ["turn:20.88.189.208:3478?transport=udp", "stun:20.88.189.208:3478"], "username": "user-1", "credential": "pass-1","iceTransportPolicy": "relay"}]',
                            },
                        ],
                        "ports": [
                            {"name": "http", "containerPort": 8080, "protocol": "TCP"},
                            *[
                                {
                                    "name": f"udp-{i}",
                                    "containerPort": 62001 + i,
                                    "protocol": "UDP",
                                }
                                for i in range(users_count * 2)
                            ],
                        ],
                    }
                ]
            },
        }
    ).create(transaction=transaction)

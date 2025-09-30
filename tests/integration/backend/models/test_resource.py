from importlib.resources import Resource
from typing import List, TypeVar
import vcr

from django.test import TestCase

from lib.k8s.resource import Pod, Resource


from config import IS_KUBERENETES_POD
from kubernetes import client, config
import vcr
from lib.k8s import KubernetesAPI
from lib.k8s.client import client


T = TypeVar("T")


class BackendKubernetesResourceTest(TestCase):
    """
    Test that Backend models interact correctly with the API
    """

    TEST_NAMESPACE = "integration-tests-kresource-creation"
    _created_resources: List[Resource]

    v1: client.CoreV1Api

    def _(self, created_resource: T) -> T:
        self._created_resources.append(created_resource)
        return created_resource


    def test_versioning(self):
        breakpoint()

    def test_rollbacks(self):
        from django.db import transaction

        from backend.interactors.pod import create

        name = "test-pod"
        users_count = 2

        pod = KubernetesAPI.Resource(
            body={
                "apiVersion": "v1",
                "kind": "Pod",
                "metadata": {
                    "name": name,
                    "namespace": 'asd',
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
                                {
                                    "name": "NEKO_EPR",
                                    "value": "62001-" + str(62001 + users_count * 2),
                                },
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
                                {
                                    "name": "http",
                                    "containerPort": 8080,
                                    "protocol": "TCP",
                                },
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
        )


        
        pod.create()
        # copy the pod.body to another variable (deepcopy)
        clone = pod.body.copy()
        pod.update(
            body={
                "ports": [
                    {
                        "name": "http",
                        "containerPort": 8080,
                        "protocol": "TCP",
                    },
                ]
            }
        )

        # Now roll back
        pod.update(body=clone)

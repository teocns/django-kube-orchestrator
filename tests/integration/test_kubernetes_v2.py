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

class KubernetesIntegrationTest(TestCase):
    """
    Ensure that factory methods are able to create Kubernetes resources
    NOTE: To add new tests, you will need to delete all cassettes files and run the tests OR create the namespace `integration-tests-kresource-creation` manually
    """

    TEST_NAMESPACE = "integration-tests-kresource-creation"
    _created_resources: List[Resource]

    v1: client.CoreV1Api

    def _(self, created_resource: T) -> T:
        self._created_resources.append(created_resource)
        return created_resource

    @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_setup.yaml")
    @classmethod    
    def setUpClass(self) -> None:
        """
        Create namespace integration tests
        """

        if IS_KUBERENETES_POD:
            config.load_incluster_config()
        else:
            config.load_kube_config()
        
        # Will raise an exception if the cluster is not reachable
        self.v1 = client.CoreV1Api()
        
        self._created_resources = []
        self.namespace = self._(
            self,
            KubernetesAPI.Namespace(
                body={
                    "metadata": {
                        "name": self.TEST_NAMESPACE
                    }
                }
            ).create()
        )


    @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_teardown.yaml")
    @classmethod
    def tearDownClass(self) -> None:
        """
        Delete all created resources
        """
        for resource in reversed(self._created_resources):
            resource.delete()
    



    def test_service_objects_configured(self):
        """
        Tests that the service resources are properly configured and discovered within the cluster, namingly:
        - STUNNer
        - NGINX-Controller
        """
        assert self.v1.read_namespaced_service("stunner", "stunner") != None
        assert self.v1.read_namespaced_service("ingress-nginx-controller", "nginx") != None
        




    @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_pod.yaml")
    def test_create_pod(self):
        """
        Leveraging on hooks, saving the Container model will create a Kubernetes Pod
        """
        
        pod: KubernetesAPI.Pod = self._(
            KubernetesAPI.Pod(
                name="integration-test-nginx", 
                namespace=self.TEST_NAMESPACE,
                body={
                    "apiVersion": "v1",
                    "kind": "Pod",
                    "metadata": {
                        "name": "integration-test-nginx",
                        "namespace": self.TEST_NAMESPACE
                    },
                    "spec": {
                        "containers": [
                            {
                                "name": "integration-test-nginx",
                                "image": "nginx:1.17.0",
                                "ports": [
                                    {
                                        "containerPort": 80
                                    }
                                ]
                            }
                        ]
                    }
                }
            ).create()
        )
        assert pod.name == "integration-test-nginx"
        assert pod.namespace == self.TEST_NAMESPACE
        

        #assert pod.body['spec']['containers'][0]['image'] == "nginx:1.17.0"
        assert pod.body_attr('spec.containers.0.image') == "nginx:1.17.0"


        



    @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_svc.yaml")
    def test_create_service(self):
        """
        Leveraging on hooks, saving the Container model will create a Kubernetes Pod
        """
        svc: KubernetesAPI.Service = self._(
            KubernetesAPI.Service(
                name="integration-test-nginx-svc",
                namespace=self.TEST_NAMESPACE,
                body={
                    "apiVersion": "v1",
                    "kind": "Service",
                    "metadata": {
                        "name": "integration-test-nginx-svc",
                        "namespace": self.TEST_NAMESPACE
                    },
                    "spec": {
                        "selector": {
                            "app": "integration-test-nginx"
                        },
                        "ports": [
                            {
                                "port": 80,
                                "targetPort": 80,
                                "protocol": "TCP",
                                "name": "http",
                                "nodePort": 30080,
                            }
                        ],
                        "type": "NodePort"
                    }
                }
            ).create()
        )

        assert svc.name == "integration-test-nginx-svc"
        assert svc.namespace == self.TEST_NAMESPACE
        assert svc.creation_timestmap is not None


        # Test updates (just update the name)
        svc.update(
            body={
                "spec": {
                    "selector": {
                        "app": "kkintegration-test-nginx"
                    },
                }
            }
        )

        assert svc.body_attr('spec.selector.app') == "kkintegration-test-nginx"


    @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_ingress.yaml")
    def test_ingress(self):
        """
        Leveraging on hooks, saving the Container model will create a Kubernetes Pod
        """
        ingress: KubernetesAPI.Ingress = self._(
            KubernetesAPI.Ingress(
                name="integration-test-nginx-ingress",
                namespace=self.TEST_NAMESPACE,
                body={
                    "kind": "Ingress",
                    "metadata": {
                        "name": "integration-test-nginx-ingress",
                        "namespace": self.TEST_NAMESPACE
                    },
                    "spec": {
                        "rules": [
                            {
                                "host": "integration-test-nginx-ingress",
                                "http": {
                                    "paths": [
                                        {
                                            "path": "/",
                                            "pathType": "Prefix",
                                            "backend": {
                                                "service": {
                                                    "name": "integration-test-nginx-svc",
                                                    "port": {
                                                        "number": 80
                                                    }
                                                }
                                            }
                                        }
                                    ]
                                }
                            }
                        ]
                    }
                }
            ).create()
        )

        # assert ingress.name == "integration-test-nginx-ingress"
        # assert ingress.namespace == self.TEST_NAMESPACE
        # assert ingress.creation_timestmap is not None

        # # Test that it updates correctly
        # ingress.update(
        #     body={
        #         "kind": "Ingress",
        #         "metadata": {
        #             "name": "updated-nginx",
        #             "namespace": self.TEST_NAMESPACE
        #         },
        #     }
        # )

        # assert ingress.name == "updated-nginx"




from django.test import TestCase
from lib.k8s.client import client
from lib.k8s.resource.kinds import Ingress, Pod, Namespace


import lib.k8s.resource.operation.factory as factory
from lib.k8s.client import v1_core, v1_net


class TestKubernetesFactory(TestCase):

    def test_factory_ingress(self):
        """
        Test that factory service is able to create a valid ResourceOperation
        """

        ingress = Ingress(
            name="test-service",
            namespace="test-namespace",
            body=client.V1Ingress(
                api_version="networking.k8s.io/v1",
                kind="Ingress",
                metadata=client.V1ObjectMeta(name="test-service"),
                spec=client.V1IngressSpec(
                    rules=[
                        client.V1IngressRule(
                            host="test-service",
                            http=client.V1HTTPIngressRuleValue(
                                paths=[
                                    client.V1HTTPIngressPath(
                                        path="/",
                                        path_type="Prefix",
                                        backend=client.V1IngressBackend(
                                            service=client.V1IngressServiceBackend(
                                                name="test-service",
                                                port=client.V1ServiceBackendPort(
                                                    number=80
                                                ),
                                            )
                                        ),
                                    )
                                ]
                            ),
                        )
                    ]
                ),
            ),
        )

        
        
        op = ingress.create()


        assert op.resource == ingress

        assert op.arguments["body"].metadata.name == "test-service"

        assert op.arguments['body'].metadata.name == 'test-service'

        assert op._rollback is not None
        assert op._rollback._delegate == v1_net.delete_namespaced_ingress
        assert op._rollback._kwargs['name'] == 'test-service'
        assert op._rollback._kwargs['namespace'] == 'test-namespace'
        
    
    def test_factory_pod(self):
        """
        Test that factory service is able to create a valid ResourceOperation
        """
        pod = Pod(
            name="test-pod",
            namespace="test-namespace",
            body=client.V1Pod(
                api_version="v1",
                kind="Pod",
                metadata=client.V1ObjectMeta(name="test-pod"),
                spec=client.V1PodSpec(
                    containers=[
                        client.V1Container(
                            name="test-pod",
                            image="test-image",
                            ports=[client.V1ContainerPort(container_port=80)],
                        )
                    ]
                ),
            ),
        )

        op = pod.create()

        assert op.resource == pod

        assert op.arguments["body"].metadata.name == "test-pod"

        assert op.arguments['body'].metadata.name == 'test-pod'

        assert op._rollback is not None
        assert op._rollback._delegate == v1_core.delete_namespaced_pod
        assert op._rollback._kwargs['name'] == 'test-pod'
        assert op._rollback._kwargs['namespace'] == 'test-namespace'
        
    def test_factory_namespace(self):
        """
        Test that factory service is able to create a valid ResourceOperation
        """
        namespace = Namespace(
            name="test-namespace",
            body=client.V1Namespace(
                api_version="v1",
                kind="Namespace",
                metadata=client.V1ObjectMeta(name="test-namespace"),
            ),
        )

        op = namespace.create()

        assert op.resource == namespace

        assert op.arguments["body"].metadata.name == "test-namespace"

        assert op.arguments['body'].metadata.name == 'test-namespace'

        assert op._rollback is not None
        assert op._rollback._delegate == v1_core.delete_namespace
        assert op._rollback._kwargs['name'] == 'test-namespace'
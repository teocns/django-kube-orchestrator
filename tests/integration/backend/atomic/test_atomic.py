from importlib.resources import Resource
from typing import List, TypeVar
import vcr

from django.test import TransactionTestCase
from backend.atomic.context import K8SAtomicOperationsContext
from backend.models.kubernetes_resource.model import KubernetesResource
from django.db.transaction import TransactionManagementError
from lib.k8s.exceptions import ResourceNotFound
from lib.k8s.resource import Pod, Resource
from lib.k8s.client import client,v1_core, v1_net
from kubernetes import client, config
import vcr
from lib.k8s import KubernetesAPI
from lib.k8s.client import client
from lib.k8s.resource.kinds.ingress import Ingress
from lib.k8s.resource.operation.exceptions import APIException


T = TypeVar("T")


class BackendKubernetesAtomicTest(TransactionTestCase):
    """
    Test that Backend models interact correctly with the API
    """

    TEST_NAMESPACE = "integration-tests-kresource-creation"
    _created_resources: List[Resource]

    v1: client.CoreV1Api

    def _(self, created_resource: T) -> T:
        self._created_resources.append(created_resource)
        return created_resource


    def test_rollback_on_create(self):

        res = None
        try:
            with K8SAtomicOperationsContext() as ctx:
                res = KubernetesResource.objects.create(
                    name='test-rollback-on-create',
                    namespace='default',
                    kind='Namespace',
                    body={
                        "apiVersion": "v1",
                        "kind": "Namespace",
                        "metadata": {
                            "name": "test-rollback-on-create",
                            "namespace": "default",
                        },
                    }
                )
                raise TransactionManagementError('Forcing Rollback')
        except TransactionManagementError:
            pass

        self.assertFalse(KubernetesResource.objects.filter(name='test-rollback-on-create').exists())
        
        try:
            res.api.read()
        except ResourceNotFound:
            pass
        else:
            self.assertEqual(res.api.body_attr('status.phase'), "Terminating")
    

    def test_rollback_on_delete(self):
        res = KubernetesResource.objects.create(
            name='test-rollback-on-delete',
            namespace='default',
            kind='Namespace',
            body={
                "apiVersion": "v1",
                "kind": "Namespace",
                "metadata": {
                    "name": "test-rollback-on-delete",
                    "namespace": "default",
                },
            }
        )
        try:
            with K8SAtomicOperationsContext() as ctx:
                res.delete()
                raise TransactionManagementError('Forcing Rollback')
        except TransactionManagementError:
            pass

        self.assertIsNotNone(KubernetesResource.objects.get(path='Namespace/default/test-rollback-on-delete'))
        
        # res.api.read() <- Will raise an error because the resource's PK is set to None even if the deletion is rolled back. Weird...
        res = KubernetesResource.objects.get(path='Namespace/default/test-rollback-on-delete')

        res.api.read() # Shouldn't raise
        
        self.assertEqual(res.api.body_attr('status.phase'), "Active")


        res.delete()

    def test_rollback_mixed(self):
        res = KubernetesResource.objects.create(
            name='dummy',
            namespace='default',
            kind='Namespace',
            body={
                "apiVersion": "v1",
                "kind": "Namespace",
                "metadata": {
                    "name": "dummy",
                    "namespace": "default",
                },
            }
        )

        try:
            with K8SAtomicOperationsContext() as ctx:
                res.delete()

                cres = KubernetesResource.objects.create(
                    name='dummsy',
                    namespace='default',
                    kind='Namespace',
                    body={
                        "apiVersion": "v1",
                        "kind": "Namespaces",
                        "metadata": {
                            "name": "dummy",
                            "namespace": "default",
                        },
                    }
                ) # <--- THIS WILL RAISE

        except APIException:
            pass



        # Deletion should have been rolled back
        self.assertIsNotNone(KubernetesResource.objects.get(path='Namespace/default/dummy')) 


    def test_rollback_on_update(self):
        """
        Simulate a real-case scenario of adding two paths to the ingress
        Roll back the transaction and ensure that the ingress is in the same state as before
        """
        res = KubernetesResource.objects.create(
            name='test-rollback-ingress',
            namespace='default',
            kind='Ingress',
            body={
                "apiVersion": "networking.k8s.io/v1",
                "kind": "Ingress",
                "metadata": {
                    "name": "asdfg-ingress",
                    "namespace": "default",
                },
                "spec": {
                    "default_backend": None,
                    "ingress_class_name": None,
                    "rules": [
                        {
                            "host": None,
                            "http": {
                                "paths": [
                                    {
                                        "backend": {
                                            "resource": None,
                                            "service": {
                                                "name": "bogus-2-tcp",
                                                "port": {"name": None, "number": 8080},
                                            },
                                        },
                                        "path": "/1",
                                        "pathType": "Prefix",
                                    },   
                                    {
                                        "backend": {
                                            "resource": None,
                                            "service": {
                                                "name": "bogus-2-tcp",
                                                "port": {"name": None, "number": 8080},
                                            },
                                        },
                                        "path": "/2",
                                        "pathType": "Prefix",
                                    },
                                ]
                            },
                        }
                    ],
                }
            }
        )

        initial_version = res.version.version
        api: Ingress = res.api
        try:
            with K8SAtomicOperationsContext() as ctx:
                api.add_path("/3", "bogus-4-tcp", 8080)
                api.add_path("/4", "bogus-4-tcp", 8080)

                assert len(api.paths) == 4
                raise TransactionManagementError('Forcing Rollback')
        except TransactionManagementError:
            pass
        
        assert len(api.paths) == 2
        assert res.version.version == initial_version
        

        res.delete()


    def test_rollback_on_update_2(self):
        """
        Simulate a real-case scenario of adding two paths to the ingress
        In this case, the second operation errors out 
        Ensure that the second operaiton is not rolled back
        """
        res = KubernetesResource.objects.create(
            name='test-rollback-ingress',
            namespace='default',
            kind='Ingress',
            body={
                "apiVersion": "networking.k8s.io/v1",
                "kind": "Ingress",
                "metadata": {
                    "name": "asdfg-ingress",
                    "namespace": "default",
                },
                "spec": {
                    "default_backend": None,
                    "ingress_class_name": None,
                    "rules": [
                        {
                            "host": None,
                            "http": {
                                "paths": [
                                    {
                                        "backend": {
                                            "resource": None,
                                            "service": {
                                                "name": "bogus-2-tcp",
                                                "port": {"name": None, "number": 8080},
                                            },
                                        },
                                        "path": "/1",
                                        "pathType": "Prefix",
                                    },   
                                    {
                                        "backend": {
                                            "resource": None,
                                            "service": {
                                                "name": "bogus-2-tcp",
                                                "port": {"name": None, "number": 8080},
                                            },
                                        },
                                        "path": "/2",
                                        "pathType": "Prefix",
                                    },
                                ]
                            },
                        }
                    ],
                }
            }
        )

        initial_version = res.version.version
        api: Ingress = res.api
        try:
            with K8SAtomicOperationsContext() as ctx:
                api.add_path("/3", "bogus-4-tcp", 8080)
                api.add_path("/4", "bogus-4-tcp", 8080,path_type='askidfji9osadjf') # <--- This will raise
        except APIException:
            pass
        
        assert len(api.paths) == 2
        assert res.version.version == initial_version
        

        res.delete()

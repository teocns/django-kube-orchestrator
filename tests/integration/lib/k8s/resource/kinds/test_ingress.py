

"""
Test that redis connection is working properly
"""

from typing import TypeVar
from django.test import TestCase

from lib.k8s.resource.kinds.ingress import Ingress
from lib.k8s.client import client
from lib.k8s.resource.kinds.namespace import Namespace
from lib.k8s.resource.operation.exceptions import APIException


T = TypeVar("T")

class KubernetesIngressTest(TestCase):
    """
    Tests that the ingress resource wrapper is working properly
    """
    def _(self, created_resource: T) -> T:
        self._created_resources.append(created_resource)
        return created_resource

    @classmethod
    def setUpClass(cls):
        cls.ingress = Ingress(name="test-ingress")

        try:
            cls.ingress.read()
        except APIException as e:
            if e.status == 404:
                cls.ingress.create(body={
                    "metadata": {
                        "name": "test-ingress",
                        "namespace": "default",
                    },
                    "spec": {
                        "rules": [
                            {
                                "host": "test-ingress",
                                "http": {
                                    "paths": [
                                        {
                                            "path": "/",
                                            "pathType": "Prefix",
                                            "backend": {
                                                "service": {
                                                    "name": "bogus-service",
                                                    "port": {"number": 80},
                                                }
                                            }
                                        }
                                    ]
                                }
                            }
                        ]
                    }
                })
            else:
                raise e
    @classmethod
    def tearDownClass(cls):
        cls.ingress.delete()

    def test_add_path(self):
        self.ingress.add_path(
            path="/123",
            path_type="Prefix",
            service="bogus-service",
            port=80,
        )

        assert self.ingress.body.spec.rules[0].http.paths[1].path == "/123"


        self.ingress.remove_path(path="/123")

        for path in self.ingress.body.spec.rules[0].http.paths:
            assert path.path != "/123"

    def test_rollback(self):
        """
        Tests that add_path operation can be rolled back
        """
        operation = self.ingress.operations.add_path(
            path="/5345439",
            path_type="Prefix",
            service="bogus-service",
            port=80,
        )

        operation.execute()

        # Assert path is there
        found = False
        for path in self.ingress.body.spec.rules[0].http.paths:
            if path.path == "/5345439":
                found = True
                break
        assert found

        operation.set_rollsback()

        # Assert path is not there anymore
        for path in self.ingress.body.spec.rules[0].http.paths:
            assert path.path != "/5345439"

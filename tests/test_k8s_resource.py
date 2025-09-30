from django.test import TestCase
from lib.k8s.client import client
from lib.k8s.resource.kinds import Ingress, Pod, Namespace


import lib.k8s.resource.operation.factory as factory
from lib.k8s.client import v1_core, v1_net
from lib.k8s.resource.resource import Resource


class TestKubernetesResource(TestCase):

    def test_attrs_initialized_from_body(self):
        """
        """


        body = {
            "apiVersion": "v1",
            "kind": "Namespace",
            "body":{
                'metadata': {
                    'name': 'asdf',
                    'labels': {
                        'app': 'test'
                    }
                }
            }
        }

        ns = Resource(body=body)

        assert ns.name == 'asdf'
        assert ns.kind == 'Namespace'
from lib.k8s.resource import Resource
from django.test import TestCase
from lib.k8s.resource.operation.handler.adapters.patch.entry import PatchOperationEntry
from lib.k8s.resource.operation.handler.adapters.patch.patch import PatchOperationAdapter

from .ingress import body

class TestKuberentesPatchOperation(TestCase):


    def test_identifier_matcher(self):
        op = PatchOperationEntry(
            op="add",
            path="/spec/rules/0/http/paths/-",
            value={
                "path": "/1233",
                "pathType": "Prefix",
            },
            identifier="path",
            operation=None
        )

        assert op.identifier_attr == "path"

        assert op.matches({
            "path": "/1233",
        })

        assert not op.matches({
            "path": "/1234",
        })


    def test_creates_appropriate_rollback_1(self):
        """
        Test that a patch rollback creates the appropriate inverse operation
        """
        original_operation = {
            "op": "add",
            "path": "/spec/rules/0/http/paths/-",
            "value":{
                "backend": {
                    "resource": None,
                    "service": {
                        "name": "bogus-1-tcp",
                        "port": {"name": None, "number": 8080},
                    },
                },
                "path": "/1(/|$)(.*)",
                "path_type": "Prefix",
            },
            "identifier": "path",
        }

        res = Resource(name="TEST",namespace="test",body=body)

        operation = res.patch(original_operation,transaction=True)
        
        adapter = PatchOperationAdapter(operation)

        op = adapter._make_rollback_op()

        assert op == [{
            "op": "remove",
            "path": "/spec/rules/0/http/paths/0"
        }]



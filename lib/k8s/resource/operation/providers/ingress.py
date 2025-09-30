from typing import TYPE_CHECKING
from unicodedata import name
from lib.k8s.client import v1_net, client


import logging
from lib.k8s.resource.operation.handler.adapters.patch.patch import PatchOperationAdapter

from lib.k8s.resource.operation.operation import ResourceOperation


logger = logging.getLogger(__name__)

if TYPE_CHECKING:
    from lib.k8s.resource.kinds.ingress import Ingress


class IngressOperations:
    
    @staticmethod
    def create(
        cls: 'Ingress',
        body: client.V1Ingress,
    ):
        return cls.operation(
            v1_net.create_namespaced_ingress,
            namespace=cls.namespace,
            body= body,
        )

    @staticmethod
    def update(
        cls: "Ingress",
        body: client.V1Ingress,
    ):
        return cls.operation(
            v1_net.patch_namespaced_ingress,
            name=cls.name,
            namespace=cls.namespace,
            body=body,
        )

    @staticmethod
    def delete(cls: 'Ingress'):
        return cls.operation(
            v1_net.delete_namespaced_ingress,
            name=cls.name,
            namespace=cls.namespace,
        )


    @staticmethod
    def read(cls: 'Ingress'):
        return cls.operation(
            v1_net.read_namespaced_ingress,
            name=cls.name,
            namespace=cls.namespace
        )


    @staticmethod
    def patch(cls: 'Ingress',body):
        return cls.operation(
            v1_net.patch_namespaced_ingress,
            name=cls.name,
            namespace=cls.namespace,
            body=body,
            adapter=PatchOperationAdapter
        )

    @staticmethod
    def replace(cls: 'Ingress',body):
        return cls.operation(
            v1_net.replace_namespaced_ingress,
            name=cls.name,
            namespace=cls.namespace,
            body=body,
        )
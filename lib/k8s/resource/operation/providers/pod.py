from typing import TYPE_CHECKING

from lib.k8s.client import v1_core, client

from .interface import IResourceOperationProvider


import logging

logger = logging.getLogger(__name__)

if TYPE_CHECKING:
    from lib.k8s.resource.resource import Resource  # noqa: F401


class PodOperations(IResourceOperationProvider):

    @staticmethod
    def create(
        cls: 'Resource',
        body: client.V1Pod,
    ):
        return cls.operation(
            v1_core.create_namespaced_pod,
            namespace=cls.namespace,
            body=body,
        )


    @staticmethod
    def update(
        cls: 'Resource',
        body: client.V1Pod,
    ): 
        return cls.operation(
            v1_core.patch_namespaced_pod,
            name=cls.name,
            namespace=cls.namespace,
            body=body,
        )


    @staticmethod
    def delete(cls: 'Resource'):
        return cls.operation(
            v1_core.delete_namespaced_pod,
            name=cls.name,
            namespace=cls.namespace,
        )

    @staticmethod
    def read(cls: 'Resource'):
        return cls.operation(
            v1_core.read_namespaced_pod,
            name=cls.name,
            namespace=cls.namespace
        )


    @staticmethod
    def patch(cls: 'Resource', body: dict):
        return cls.operation(
            v1_core.patch_namespaced_pod,
            name=cls.name,
            namespace=cls.namespace,
            body=body,
        )
    
    @staticmethod
    def replace(cls,body):
        return cls.operation(
            v1_core.replace_namespaced_pod,
            name=cls.name,
            namespace=cls.namespace,
            body=body,
        )
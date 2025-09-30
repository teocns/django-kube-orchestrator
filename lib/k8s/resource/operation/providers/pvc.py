from typing import TYPE_CHECKING

from lib.k8s.client import v1_core, client

from .interface import IResourceOperationProvider


import logging

logger = logging.getLogger(__name__)

if TYPE_CHECKING:
    from lib.k8s.resource import PersistentVolumeClaim  # noqa: F401


class PersistentVolumeClaimOperations(IResourceOperationProvider):

    @staticmethod
    def create(
        cls: 'PersistentVolumeClaim',
        body: client.V1PersistentVolumeClaim,
    ):
        return cls.operation(
            v1_core.create_namespaced_persistent_volume_claim,
            namespace=cls.namespace,
            body=body,
        )


    @staticmethod
    def update(
        cls: 'PersistentVolumeClaim',
        body: client.V1PersistentVolumeClaim,
    ): 
        return cls.operation(
            v1_core.replace_namespaced_persistent_volume_claim,
            name=cls.name,
            namespace=cls.namespace,
            body=body,
        )


    @staticmethod
    def delete(cls: 'PersistentVolumeClaim'):
        return cls.operation(
            v1_core.delete_namespaced_persistent_volume_claim,
            name=cls.name,
            namespace=cls.namespace,
        )

    @staticmethod
    def read(cls: 'PersistentVolumeClaim'):
        return cls.operation(
            v1_core.read_namespaced_persistent_volume_claim,
            name=cls.name,
            namespace=cls.namespace
        )


    @staticmethod
    def patch(cls: 'PersistentVolumeClaim', body: dict):
        return cls.operation(
            v1_core.patch_namespaced_persistent_volume_claim,
            name=cls.name,
            namespace=cls.namespace,
            body=body,
        )
    
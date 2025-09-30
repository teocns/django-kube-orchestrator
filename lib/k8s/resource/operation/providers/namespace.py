from typing import TYPE_CHECKING
from lib.k8s.resource.operation.operation import ResourceOperation
from lib.k8s.resource.operation.providers.interface import IResourceOperationProvider

import logging

from lib.k8s.client import v1_core, client

if TYPE_CHECKING:
    from lib.k8s.resource.kinds.namespace import Namespace

logger = logging.getLogger(__name__)


class NamespaceOperations(IResourceOperationProvider):

    @staticmethod
    def create(
        cls: 'Namespace',
        body: client.V1Namespace,
    ):
        """
        Creates a namespace
        """
        return cls.operation(
            v1_core.create_namespace,
            body=body,
        )
        

    @staticmethod
    def update(cls: 'Namespace', body: client.V1Namespace):
        """
        Updates a namespace
        """
        return cls.operation(
            v1_core.patch_namespace,
            name=cls.name,
            body=body,
        )
    
    @staticmethod
    def delete(cls: 'Namespace'):
        """
        Deletes a namespace
        """
        return cls.operation(
            v1_core.delete_namespace,
            name=cls.name,
        )


    @staticmethod
    def read(
        cls: 'Namespace',
    ):
        """
        Reads a namespace
        """
        return cls.operation(
            v1_core.read_namespace,
            name=cls.name,
        )
        
    @staticmethod
    def replace(cls, body):
        return cls.operation(
            v1_core.replace_namespace,
            name=cls.name,
            body=body,
        )




from abc import ABC
from typing import TYPE_CHECKING
import uuid
from lib.k8s.resource.operation.enum import OPERATIONS
from lib.k8s.resource.operation.exceptions import RollbackException, RollbackNotSupportedError

from lib.k8s.resource.operation.handler.adapters.interface import IOperationAdapter

import time

from lib.utils.obj import set_obj_attr

if TYPE_CHECKING:
    from lib.k8s.resource.resource import Resource
    from lib.k8s.resource.operation.operation import ResourceOperation

import logging


log = logging.getLogger(__name__)


class BaseOperationAdapter(IOperationAdapter):

    """
    An operation adapter provides a way to execute a ResourceOperation
    In a specific way, i.e. by patching a resource, or by creating a resource
    """

    operation: 'ResourceOperation'

    def __init__(self, operation: 'ResourceOperation') -> None:
        self.operation = operation
    
    def execute(self, *args, **kwargs):
        self.set_body_version(str(uuid.uuid4()))
        result = self.operation.delegate(**self.operation.arguments)
        # Update the resource body with the result of the operation
        log.info(f"Executed {self.operation} on {self.resource}")
        return result


    def set_body_version(self,version):
        """
        Applies a version to the body of the resource
        """
        if self.operation.is_rollback:
            return
        
        if self.operation.type == OPERATIONS.CREATE or self.operation.type == OPERATIONS.UPDATE:
            body = self.operation.body
            set_obj_attr(body, 'metadata.labels.version', version)
    @property
    def resource(self) -> 'Resource':
        return self.operation.resource

    @property
    def resource_kind(self):
        return self.operation.resource

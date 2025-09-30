from typing import TYPE_CHECKING
from lib.k8s.client import client
from lib.k8s.resource.operation.exceptions import APIException
from lib.k8s.resource.operation.handler.adapters.interface import IOperationAdapter
from lib.k8s.resource.types import ResourceBody
from lib.utils.obj import dict_to_obj, get_obj_attr


if TYPE_CHECKING:
    from lib.k8s.resource.operation.operation import ResourceOperation

import logging
log = logging.getLogger(__name__)
class OperationHandler:


    adapter: IOperationAdapter
    

    def __init__(
        self,
        adapter: IOperationAdapter,
        operation: 'ResourceOperation'
    ):
        
        self.operation = operation
        self.adapter = adapter(operation)
        
    
    def execute(self):
        """
        Executes a `ResourceOperation`
        """
        self.operation.resource.on_operation_started(self.operation)

        try:
            result: ResourceBody = dict_to_obj(self.adapter.execute())
        except client.ApiException as e:
            raise APIException(e,self.operation)
        if result.kind == self.operation.resource.kind and type(result) != client.V1Status:
            #log.warning(f"Resource {self.operation.resource} has no resourceVersion:\n{result}")
            self.operation.resource.set_synced_body(result,sender=self.operation)
        else:
            log.warning(f"Unexpected result kind {result.kind} for operation {self.operation}:\n{result}")
            #raise Exception(f"Unexpected result kind {result.kind} for operation {self.operation}")
    

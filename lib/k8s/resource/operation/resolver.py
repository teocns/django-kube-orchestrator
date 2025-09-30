


import time
from typing import TYPE_CHECKING, Iterable, List, Union
from lib.k8s.resource.interface import IResource
from lib.k8s.resource.operation.enum import OPERATIONS
from lib.k8s.resource.operation.factory import OperationsFactory
from lib.k8s.resource.operation.handler.adapters.base import BaseOperationAdapter
from lib.k8s.resource.operation.handler.adapters.patch.entry import PatchOperationEntry, PatchOperationEntryDict
from lib.k8s.resource.operation.operation import ResourceOperation
from lib.k8s.utils.resource import sanitize_body_for_creation
from lib.utils.obj import set_obj_attr





import logging

log = logging.getLogger(__name__)

class OperationResolverMixIn(IResource):
    """
    A MixIn that resources can use to resolve operations
    """

    __resolve_to_operation = False

    @classmethod
    def _resolve(cls, self, operation: OPERATIONS, *args, **kwargs) -> Union[ResourceOperation, IResource]:
        ops_factory = OperationsFactory.kind(self.kind)
        
        if (make_operation := getattr(ops_factory, operation.value, None)) is not None:
            res_op: ResourceOperation = make_operation(self,*args,**kwargs)
            res_op.type = operation
            return self._handle(res_op)
            
        raise NotImplementedError(f"Operation {operation.value} not implemented for {self.kind}")
    
    def _handle(self, operation: ResourceOperation):
        """
        Handle the operation workflow
        """
        if self.__resolve_to_operation:
            self.__resolve_to_operation = False
            return operation
        return operation.execute()

    def create(self, *args, body=None, **kwargs):
        if body is None:
            if self.body is not None:
                body = self.body
            else:
                body = self.default_body()  

        sanitize_body_for_creation(body)
        return self._resolve(self, OPERATIONS.CREATE, *args,body=body, **kwargs)

    def read(self,*args, **kwargs):
        return self._resolve(self, OPERATIONS.READ, *args, **kwargs)

    def update(self,*args,**kwargs):
        #self._set_version(self.body)
        return self._resolve(self, OPERATIONS.UPDATE, *args, **kwargs)


    def delete(self,*args,**kwargs):
        return self._resolve(self, OPERATIONS.DELETE, *args, **kwargs)
       
    def patch(self,*patch_json: Iterable[PatchOperationEntryDict],**kwargs):
        """
        Use JSON patch to update the resource
        https://kubernetes.io/docs/reference/kubectl/cheatsheet/#patching-resources

        Example:
        """
        return self._resolve(self,OPERATIONS.PATCH, body=[*patch_json], **kwargs)
    
    def replace(self,*args,body=None,**kwargs):
        if not body:
            raise ValueError("Body is required for replace operations")
        sanitize_body_for_creation(body)
        kwargs.update(body=body)
        return self._resolve(self, OPERATIONS.REPLACE, *args, **kwargs)

    def operation(self,callable,*,adapter=BaseOperationAdapter,**kwargs):
        return ResourceOperation(
            self,
            delegate=callable,
            adapter=adapter,
            **kwargs
        )
    
    @property
    def operations(self):
        """
        Patches the execute method to return an operation instead of executing it
        I.E

        ingress = Ingress(...)
        operation = ingress
            .operations <-- self.__resolve_to_operation = True
            .read() <-- self.__resolve_to_operation = False
        operation.execute()
        """
        self.__resolve_to_operation = True
        return self


    def _set_version(self, body:dict, version=str(time.time())):
        """
        The version defaults to the current POSIX time
        """
        return
        if type(body) is dict:
            if not 'labels' in body['metadata']:
                body['metadata']['labels'] = {}

            body['metadata']['labels']['version'] = version
        elif body is object:
            if not getattr(body.metadata, 'labels', None):
                body.metadata.labels = {}
            body.metadata.labels['version'] = version

            


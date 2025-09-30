from ctypes import Union
import uuid
from jsonpatch import JsonPointer




from enum import Enum
from typing import TYPE_CHECKING, TypedDict

from lib.k8s import client
from lib.k8s.resource.types import ResourceBody



if TYPE_CHECKING:
    from lib.k8s.resource.operation.handler.adapters.patch.patch import PatchOperationAdapter


class PATCH_OPERATIONS(Enum):
    ADD = 'add'
    REMOVE = 'remove'
    REPLACE = 'replace'
    MOVE = 'move'
    COPY = 'copy'
    TEST = 'test'


    def __eq__(self, other):
        if isinstance(other, PATCH_OPERATIONS):
            return self.value == other.value
        return self.value == other


from dataclasses import dataclass



class PatchOperationEntryDict(TypedDict):
    op: str
    path: str
    value: str




class PatchOperationEntry(object):
    """
    Represent a single JSON Patch operation

    identifier_attr is required for identifying values within a list
    """
    op: str
    path: str
    value: str

    identifier_attr: str

    def __init__(
        self,
        op: str,
        path: str,
        operation: 'PatchOperationAdapter',
        value: str=None,
        identifier: str = None,
    ):
        self.op = op
        self.path = path
        self.value = value
        self.identifier_attr = identifier
        self.operation = operation


    def revert(self):
        """
        Create a revert operation for the current operation

        Ideally we would perform a two operations:

        - A test operation to ensure the value we're targeting is in path
        - The actual operation

        In the current environment we can avoid doing this since we're using redis locks for guaranteeing atomicity
        """
        # TODO: Add tests
        body = self.operation.resource.body

        if not isinstance(body,dict):
            body = body.to_dict()

        revert = PatchOperationEntryDict(
            op=self._reverse_operation(),
            path=self.find_target_path(body),
            value=self.value
        )
        
        if revert['op'] == PATCH_OPERATIONS.REMOVE:
            del revert['value']
        return revert
    

        

    def find_target_path(self,body):
        """
        Get the effective path of the operation in the body
        # CASES 
        - ADD Operation on path `/spec/rules/0/http/paths/-` -> `/spec/rules/0/http/paths/<index>`
        """

        p = JsonPointer(pointer=self.path)

        res = p.get(body)

        # If the operation target is a list, we need to find the index of the operation + the identifier
        if iterables := getattr(res,'list_',False):
            # Iterate over the list (in reverse) and find the operation that matches the current operation
            for index, op_entry in enumerate(iterables):
                if self.matches(op_entry):
                    # Path at this point might be something like `/spec/rules/0/http/paths/-`
                    # We need to replace the `-` with the index of the operation and the identifier
                    if self.path.endswith('-'):
                        return self.path[:-1] + str(index)
                    else:
                        return self.path
        else:
            return self.path


    def matches(self,other):
        """
        Check if the operation matches the contents of a target object
        Leverage on the identifier attribute to compare values 
        """
        return self.value[self.identifier_attr] == other[self.identifier_attr]

    def _reverse_operation(self):
        """
        Returns the inverse operation for the current operation
        """
        if self.op == PATCH_OPERATIONS.ADD:
            return PATCH_OPERATIONS.REMOVE.value
        elif self.op == PATCH_OPERATIONS.REMOVE:
            return PATCH_OPERATIONS.ADD.value
        else:
            raise ValueError(f'Cannot inverse operation {self.op}')

    # def abs_path(self):
    #     """
    #     Returns a path that is not ambiguous and references to an object
    #     I.E If the path points to an array for ending with `-`, returns a truncated path
    #     """
        

    # @classmethod
    # def find_in_body(cls,body: dict):
    #     """
        
    #     """
    #     pass
    # # def parse(self):
    # #     """
    # #     Iterates over the operations in the context
    # #     """
    


from typing import TYPE_CHECKING
from kubernetes.client.exceptions import ApiException


if TYPE_CHECKING:
    from lib.k8s.resource.operation.operation import ResourceOperation



class RollbackNotSupportedError(Exception):
    pass

class RollbackException(Exception):
    pass


class APIException(Exception):

    operation: 'ResourceOperation'

    api_exception: ApiException


    @property
    def reason(self):
        return self.api_exception.reason

    @property
    def status(self):
        return self.api_exception.status

    def __init__(self, ex: ApiException, operation: 'ResourceOperation',/):
        
        self.operation = operation
        self.api_exception = ex


    # On raise, raise self.api_exception
    def __str__(self):
        return f"OperationAPIException: {self.api_exception}"

    def __repr__(self):
        return f"OperationAPIException: {self.api_exception}"
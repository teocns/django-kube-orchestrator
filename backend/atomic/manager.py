
import logging
from operator import truediv
import time
from typing import TYPE_CHECKING, List

from lib.k8s import client
from lib.k8s.resource.operation.exceptions import APIException


if TYPE_CHECKING:
    from lib.k8s.resource.operation.operation import ResourceOperation

log = logging.getLogger(__name__)
class K8SAtomicOperationsManager:
    
    rollback_operations: List['ResourceOperation']

    def __init__(self) -> None:
        self.rollback_operations = []

    def on_rollback(self, operation):
        """
        Rollback the operation
        """
        self.rollback_operations.append(operation)


    def rollback(self, exception):
        """
        Rollback all operations
        """
        # Filter rollback operations that should not be rolled back
        ops = list(filter(lambda op: self.should_rollback(op,exception), self.rollback_operations))
        log.info("Rolling back %s operations" % len(ops))
        for operation in reversed(ops):
            if not self.should_rollback(operation, exception):
                continue
            retries_left = 10
            while retries_left > 0:    
                try:
                    operation.execute()
                    break
                except APIException as e:
                    if e.status == 404:
                        raise e
                    log.info('Rollback %s fail: API Error %s:%s. Retrying %s more times' % (
                        operation,
                        e.status, e.reason, retries_left
                    ))
                    time.sleep(2)
                    retries_left -= 1
                    if retries_left == 0:
                        raise e

    def should_rollback(self,rollback_operation: 'ResourceOperation', exception):
        """
        Returns True if the manager should rollback an operation
        Avoids rolling back operations that were never executed
        """
        if isinstance(exception, APIException):
            if exception.operation == rollback_operation.rollsback:
                return False
        return True
        
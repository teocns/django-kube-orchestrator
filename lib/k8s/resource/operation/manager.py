




from typing import TYPE_CHECKING, List
from lib.k8s.resource.operation.exceptions import RollbackException, RollbackNotSupportedError

import logging

log = logging.getLogger(__name__)


if TYPE_CHECKING:
    from lib.k8s.resource.operation.operation import ResourceOperation


class OperationsManager:

    operations: List['ResourceOperation'] = []

    rollback = True

    rolling_back = False


    def __init__(self) -> None:
        self.operations = []

    def register(self,operation: 'ResourceOperation'):
        """
        Register an operation in the managed context
        Helpful to be later rolled back
        """
        if not self.rolling_back:
            self.operations.append(operation)

    def clear(self):
        """
        Clear all operations in the managed context
        """
        self.operations = []


    def rollback(self):
        """
        Rollback all operations in the managed context
        """
        self.rolling_back = True
        for operation in self.operations:
            try:
                operation.set_rollsback()
            except RollbackException as e:
                log.exception(e)
            except RollbackNotSupportedError:
                pass
            
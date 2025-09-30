

from typing import TYPE_CHECKING
from django.db import DEFAULT_DB_ALIAS, transaction
from backend.atomic.signals import K8SAtomicOperationSignals
from lib.k8s.resource.operation.manager import OperationsManager

import logging

if TYPE_CHECKING:
    from lib.k8s.resource.operation.operation import ResourceOperation

log = logging.getLogger(__name__)


from .manager import K8SAtomicOperationsManager

class K8SAtomicOperationsContext(transaction.Atomic):
    """
    An Atomic context manager that rolls back operations

    Has context upon created KubernetesResource's versions
    When failed, rolls back to the previous version
    """

    signals: K8SAtomicOperationSignals
    manager: K8SAtomicOperationsManager
    def __init__(self, *args,**kwargs):
        self.created_entities = []
        self.manager = K8SAtomicOperationsManager()
        self.signals = K8SAtomicOperationSignals(self.manager)
        super().__init__(
            DEFAULT_DB_ALIAS,
            True,
            False
        )

    def __enter__(self):
        # Call the superclass method to enter the transaction
        super().__enter__()
        # Set up a signal to track when entities are created
        self.signals.connect()

    def __exit__(self, exc_type, exc_value, traceback):
        # Deregister the signal
        self.signals.disconnect()

        if exc_type is not None:
            self.manager.rollback(exc_value)
        # Call the superclass method to exit the transaction
        return super().__exit__(exc_type, exc_value, traceback)



    
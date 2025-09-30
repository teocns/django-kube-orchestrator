from typing import TYPE_CHECKING, Callable
import uuid

from lib.k8s.resource.operation.handler.handler import OperationHandler


if TYPE_CHECKING:
    from lib.k8s.resource.resource import Resource


from .enum import OPERATIONS
import logging


log = logging.getLogger(__name__)


class ResourceOperation:
    """
    An API operation upon a resource
    Initializes with (func, **kwargs)

    # Example
    ResourceOperation[Ingress](
        v1_net.create_namespaced_ingress,
        namespace=namespace,
        body=body,
    )
    """

    type: OPERATIONS
    resource: "Resource"

    delegate: Callable
    arguments: dict
    handler: OperationHandler

    

    # Kwargs is typed based on args of api_fn
    def __init__(self, resource: "Resource", *, delegate, adapter, **arguments) -> None:
        self.resource = resource
        self.delegate = delegate
        self.arguments = arguments

        ####################
        self.handler = OperationHandler(adapter=adapter, operation=self)

        ####################
        self.is_rollback = False
        self._rollsback = None

    def execute(self) -> "Resource":
        return self.handler.execute()

    @property
    def body(self):
        return self.arguments.get("body")

    def __repr__(self) -> str:
        return "<%sOperation %s>" % (
            "[Rollback]" if self.is_rollback else "",
            self.delegate.__name__,
        )

    # Won't notify resource sync if set to True
    is_rollback: bool = False

    def set_rollsback(self, operation: "ResourceOperation") -> "Resource":
        """
        Specify the operation this instance rolls back to
        """
        self.is_rollback = True
        self._rollsback = operation
        return self

    @property
    def rollsback(self) -> "ResourceOperation":
        return self._rollsback

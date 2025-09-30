





from typing import TYPE_CHECKING, Callable


if TYPE_CHECKING:
    from lib.k8s.resource.operation.operation import ResourceOperation


class ResourceEventsMixin(object):

    
    _listeners: list[Callable[[dict], None]]


    current_operation: 'ResourceOperation' = None

    def __init__(self, *args,**kwargs) -> None:
        self._listeners = []
        super().__init__(*args,**kwargs)
    
    def on_synced(self, listener: Callable[[dict], None]) -> None:
        self._listeners.append(listener)
    
    def notify_synced(self,**kwargs) -> None:
        for listener in self._listeners:
            listener(**kwargs)

    def on_operation_started(self, operation: 'ResourceOperation',**kwargs) -> None:
        self.current_operation = operation
        # for listener in self._listeners:
        #     listener(operation=operation,**kwargs)
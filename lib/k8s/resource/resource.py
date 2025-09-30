from typing import TYPE_CHECKING
from lib.k8s.resource.interface import IResource
from lib.k8s.resource.mixins.lock import LockProviderMixIn
from lib.k8s.resource.mixins.events import ResourceEventsMixin
from lib.k8s.resource.operation.resolver import OperationResolverMixIn
from lib.k8s.resource.types import ResourceBody
from lib.utils.obj import get_obj_attr
import datetime
import time
import logging

log = logging.getLogger(__name__)

if TYPE_CHECKING:
    from lib.k8s.resource.operation.operation import ResourceOperation

class Resource(
    ResourceEventsMixin,
    LockProviderMixIn,
    OperationResolverMixIn,
    IResource
):
    
    _body: ResourceBody


    _kind: str
    _name: str
    _namespace: str
    


    def __init__(self, name=None, namespace=None, kind=None,body = None, **kwargs) -> None:
        self._body = body
        self._kind = kind
        self._name = name 
        self._namespace = namespace
        super().__init__(**kwargs)


    @property
    def body(self):
        return self._body

    @property
    def namespace(self):
        return self.body_attr('metadata.namespace') or self._namespace

    @property
    def name(self):
        return self.body_attr('metadata.name') or self._name

    @property
    def kind(self):
        return self.body_attr('kind') or self._kind

    @body.setter
    def body(self, body) -> ResourceBody:
        """
        Represents the real resource body
        """
        if not self._name:
            self._name = self.body_attr('metadata.name')
        if not self._namespace:
            self._namespace = self.body_attr('metadata.namespace')
        self._previous_body = self._body
        self._body = body

    def set_synced_body(self, body, sender: 'ResourceOperation'):
        """
        Set the resource's body after it has been synced remotely
        """
        self.body = body
        if not sender.is_rollback:
            self.notify_synced(sender=sender)

    def body_attr(self, attr):
        return get_obj_attr(self.body, attr)

    def default_body(self):
        raise NotImplementedError(f"default_body() must be implemented by {self.__class__.__name__}")


    @property
    def creation_timestmap(self) -> datetime.datetime:
        return self.body_attr('metadata.creation_timestamp')
    
    @property
    def version(self):
        return self.body_attr('metadata.labels.version') or 'default'

    @property
    def synced(self):
        """
        Tells whether the resource has been synced remotely
        """
        return self.body_attr('metadata.creation_timestamp') is not None

    def __repr__(self):
        return f"<{self.kind}: {self.namespace}/{self.name}>"

    @property
    def status(self):
        return self.body_attr('status.phase')

    def wait_for_status(self, status: str, timeout=30):
        """
        Wait for the resource to reach a specific status
        """
        while self.status != status:
            if timeout % 0.5 == 0:
                # Only log every 3 seconds
                log.info(f'{self} is waiting for status {status}. Current status: {self.status}')
            time.sleep(0.1)
            timeout -= 0.1
            if timeout <= 0:
                raise TimeoutError(f"Timed out waiting for {self} to reach status {status}")
            self.read()
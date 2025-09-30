

from typing import TYPE_CHECKING

from django.db import IntegrityError
from backend.models.kubernetes_resource.version import KubernetesResourceVersion
from lib.k8s.resource.factory import resource_cls_by_class
import logging



log = logging.getLogger(__name__)


if TYPE_CHECKING:
    from lib.k8s.resource.operation.operation import ResourceOperation
    from .model import KubernetesResource

from lib.k8s.resource import Resource



class KubernetesResourceAPIManager:
    """
    This class is responsible for keeping the API resource in sync with the entity.
    """
    _resource: Resource

    running_operation: 'ResourceOperation'

    def __init__(
        self,
        entity: 'KubernetesResource',
    ) -> None:
        """Return a singleton instance of the KubernetesAPI.Resource"""
        self.entity = entity
        
        self._resource: Resource = self._make_resource_cls(
            kind=entity.kind
        )(name=entity.name, namespace=entity.namespace, body=entity.body,kind=entity.kind,**entity.custom_fields)
        
        self._resource.on_synced(self.on_synced)


    def on_synced(self,*args,sender: 'ResourceOperation', **kwargs) -> None:
        """
        Listen to Resource body updates from remote API 
        """
        if self.entity.is_deleting:
            log.debug(f"Skipping sync for {self.entity} because it is being deleted")
            return
        ver = self._resource.version or 'default'
        
        version = KubernetesResourceVersion(
            version=ver,
            body=self._resource.body,
            action="def",
            resource=self.entity
        )
        


        previous = self.entity.versions.last()

        if previous and previous.version != version.version:
            version.previous = previous
    
        try:
            version.save(operation=sender)
            log.info(f"Saved {version}")
        except IntegrityError:
            # We don't want to save the same version
            # Skip IntegrityError: (1062, "Duplicate entry '0' for key 'backend_kubernetesresourceversion_version_e6f07ffe_uniq'")
            log.warning(f"Skipping un-updated version: {version}")
        else:
            self.entity.versions.add(version)
    

    @classmethod
    def _make_resource_cls(cls, kind: str) -> type:
        """
        Create a Resource class for the given kind
        """
        
        return resource_cls_by_class(kind)
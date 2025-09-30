from django.db import models, transaction
from backend.models.kubernetes_resource.api_manager import KubernetesResourceAPIManager
from backend.models.kubernetes_resource.mixins import LifecycleMixins
from lib.k8s.constants import RESOURCE_KINDS
from lib.k8s.utils.resource import validate_resource_name
from lib.k8s import KubernetesAPI

import logging

from lib.utils.hash import md5


log = logging.getLogger(__name__)
import datetime


from .version import KubernetesResourceVersion

def body_serialzier(value):
    if isinstance(value, datetime.datetime):
        return value.isoformat()
    # Add additional serialization functions here
    return value


class KubernetesResource(
    LifecycleMixins,
    models.Model
):
    """
    All KubernetesResources reflect a resource within the remote cluster
    """
    id = models.AutoField(primary_key=True)
    
    path = models.CharField(max_length=100, unique=True) # self.kind/self.namespace/self.name
    
    # Immutable resources should always be present in the cluster (immutable) for the application to effectively run
    immutable = models.BooleanField(default=False)
    
    # ----------------------------------------
    kind = models.CharField(max_length=50)
    name = models.CharField(max_length=100)
    namespace = models.CharField(max_length=100)
    # ----------------------------------------
    # Custom fields
    custom_fields = models.JSONField(default=dict)
    # ----------------------------------------
    # Related manager from the KubernetesResourceVersion model (resource = models.ForeignKey('KubernetesResource', on_delete=models.CASCADE, related_name="versions"))
    
    @property
    def versions(self) -> models.QuerySet[KubernetesResourceVersion]:
        return self._versions
    @property
    def version(self) -> KubernetesResourceVersion:
        return self.versions.last()

    # ----------------------------------------
    __body = None
    def __init__(self, *args, body=None, **kwargs) -> None:
        setattr(self, "__body", body)
        super().__init__(*args, **kwargs)
    
    @property
    def body(self):
        """
        Returns the current version
        """
        if self.exists and (ver := self.version):
            return ver.body
        return self.__body

    # @body.setter
    # def body(self, value):
    #     log.warning("Setting body directly is not recommended. Use the KubernetesResourceVersion model instead")
    #     self.__body = value

    # ----------------------------------------
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # ----------------------------------------
    _api_manager: KubernetesResourceAPIManager = None

    @property
    def api(self) -> KubernetesAPI.Resource:
        """Return a singleton instance of the KubernetesAPI.Resource"""
        if self._api_manager is None:
            self._api_manager = KubernetesResourceAPIManager(self)
        return self._api_manager._resource
    # ----------------------------------------

    def validate(self):
        assert validate_resource_name(self.name), f"Invalid resource name: {self.name}"
        assert validate_resource_name(
            self.namespace
        ), f"Invalid namespace name: {self.namespace}"
        assert self.kind in RESOURCE_KINDS, f"Invalid resource kind: {self.kind}"


    
    def sync(self):
        if not self.exists:
            # Attempt to find in Database
            try:
                self = self.__class__.objects.get(name=self.name, namespace=self.namespace, kind=self.kind)
            except self.__class__.DoesNotExist:
                # Create the resource
                self.save()
        else:
            self.api.read()



    ########################################

    
    def save(
        self, 
        *args, 
        create_remote=True, 
    **kwargs):
        """
        Save the resource to the database
        Signals will run to sync with the remote cluster

        # Parameters
        create_remote (bool): If False, the resource will not be created in the remote cluster; the operation will error if the resource does not exist in the cluster
        """
        setattr(self, "__create_remote", create_remote)
        self.path = f"{self.kind}/{self.namespace}/{self.name}".replace("//", "/")
        # Force an atomic transaction - This is needed for signals to work atomically
        with transaction.atomic():
            return super().save(*args, **kwargs)


    ########################################
            
    def __repr__(self):
        return f"<[DB]{self.path}>".replace("//", "/")

    

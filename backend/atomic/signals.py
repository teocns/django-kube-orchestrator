





from typing import TYPE_CHECKING
from backend.atomic.manager import K8SAtomicOperationsManager


#if TYPE_CHECKING:
from backend.models.kubernetes_resource.model import KubernetesResource
from backend.models.kubernetes_resource.version import KubernetesResourceVersion


from django.db.models.signals import pre_delete, pre_save, post_save, post_delete


from lib.k8s.resource.operation.operation import ResourceOperation


# Connect post_save on KubernetesResource


class K8SAtomicOperationSignals:
    """
    Signals that operate within the context of an atomic [transactional] block
    """
    

    manager : K8SAtomicOperationsManager


    
    def __init__(self, manager: K8SAtomicOperationsManager) -> None:
        self.manager = manager

    def connect(self):
        #self.__post_save = post_save.connect(self.on_save)
        self.__pre_delete = pre_delete.connect(self.after_delete,sender=KubernetesResource)
        self.__pre_save = post_save.connect(self.after_save,sender=KubernetesResource)
        self.__post_save_vr = post_save.connect(self.after_version_save,sender=KubernetesResourceVersion)

    def disconnect(self):
        #post_save.disconnect(self.__post_save)
        pre_delete.disconnect(self.__pre_delete)
        pre_save.disconnect(self.__pre_save)
        post_save.disconnect(self.__post_save_vr)

    def after_delete(self,sender, instance: 'KubernetesResource', **kwargs):
        """
        On KubernetesResource DELETE
        """
        # Register the rollback operation from the deleted resource
        rollback_operation = instance.api.operations.create(body=instance.api.body).set_rollsback(instance.api.current_operation)
        self.manager.on_rollback(rollback_operation)

    def after_save(self,sender, instance: 'KubernetesResource',created=False,**kwargs):
        """
        On KubernetesResource modified (CREATE or UPDATE)
        """
        if created:
            rollback_operation = instance.api.operations.delete().set_rollsback(instance.api.current_operation)
            self.manager.on_rollback(rollback_operation)

    def after_version_save(self,sender, instance: 'KubernetesResourceVersion', created, operation: ResourceOperation=None, **kwargs):
        has_recent_versions = instance.previous is not None
        if created and has_recent_versions:
            rollback_operation = instance.resource.api.operations.replace(
                body=instance.previous.body
            ).set_rollsback(operation)
            self.manager.on_rollback(rollback_operation)
        
            


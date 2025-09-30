"""
Signals that are fired when CRUD operations are performed on a KubernetesResource
"""

from django.db.models.signals import pre_save, post_save, post_delete, pre_init, pre_delete
from django.dispatch import receiver

from backend.models.kubernetes_resource import KubernetesResource

from lib.k8s.client import client

import logging

from lib.k8s.resource.operation.exceptions import APIException

log = logging.getLogger(__name__)






@receiver(post_save, sender=KubernetesResource)
def post_save(sender, instance:KubernetesResource, created, **kwargs):
    """
    Hook on post KubernetesResource's save()
    Note: Make sure this is called within a transactional context
    """
    if created:
        if not instance.api.synced:
            try:
                instance.api.read()
                log.warning(f"Resource {instance} found in the cluster. Reading instead of creating...")
            except APIException as ex:
                if ex.status == 404:
                    # Resource does not exist, create it
                    if not getattr(instance,'__create_remote',False):
                        raise Exception(f"Resource does not exist in the cluster. Set __create_remote=True to create the resource.")
                    log.info(f'Resource {instance.__repr__()} does not exist in the cluster. Creating...')
                    instance.api.create(body=getattr(instance,'__body',None))
                else:
                    raise ex
            


    


@receiver(pre_delete, sender=KubernetesResource)
def pre_delete(sender, instance:KubernetesResource, **kwargs):
    """
    Hook on pre KubernetesResource's delete()
    Make sure this is called within a transactional context
    """
    if instance.immutable:
        raise Exception("Cannot delete immutable resources")


# Pre delete
@receiver(post_delete, sender=KubernetesResource)
def post_delete(sender, instance:KubernetesResource, **kwargs):
    """
    Hook on post KubernetesResource's delete()
    Make sure this is called within a transactional context
    """
    # Delete the resource
    from lib.k8s.client import client
    try:
        instance.api.delete()
    # Except 404 and skip
    except APIException as e:
        if e.status != 404:
            raise e
        log.warning(f"Resource {instance} not found in the remote cluster when deleting. Skipping...")


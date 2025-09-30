"""
Signals that are fired when CRUD operations are performed on a KubernetesResource
"""

from django.db.models.signals import pre_save, post_save, post_delete, pre_init, pre_delete, pre_save
from django.dispatch import receiver
from backend.models.container import Container
from backend.models.kubernetes_resource import KubernetesResource
from backend.resources_factory.pod import make_app_pod
from backend.resources_factory.service import make_app_tpc_service, make_app_udp_service
from backend.resources_factory.udp_route import make_udp_route

from lib.k8s.client import client

import logging

from lib.k8s.resource.kinds.ingress import Ingress
from lib.k8s.resource.kinds import *

log = logging.getLogger(__name__)

import time



@receiver(post_save, sender=Container)
def post_save(sender, instance:Container, created, **kwargs):
    return
    """
    Hook on post Container's save()
    Note: Make sure this is called within a transactional context


    Workflow:

    1. Create a Pod (container) with the specified image
    2. Create Services (TCP, UDP) for the Pod
    3. Modify the NGINX Ingress Controller to route traffic to the Pod
    """
    
    if created:
        
        
        create_resource = lambda *args,**kwargs: instance.kresources.add(KubernetesResource.objects.create(*args,**kwargs))

        

        # Create the volume for the pod

        pvc: PersistentVolumeClaim = make_app_pvc(instance)
        

        create_resource(
            kind=pvc.kind,
            name=pvc.name,
            namespace=pvc.namespace,
            body=pvc.body
        )
        

        # Wait until the PVC is bound
        #pvc.wait_for_bound()

        # Create a POD
        pod: Pod = make_app_pod(instance,pvc)

        create_resource(
            kind=pod.kind,
            name=pod.name,
            namespace=pod.namespace,
            body=pod.body
        )



        # Create TCP and UDP services
        tcp_service: Service = make_app_tpc_service(instance)

        create_resource(
            kind=tcp_service.kind,
            name=tcp_service.name,
            namespace=tcp_service.namespace,
            body=tcp_service.body
        )



        udp_service: Service = make_app_udp_service(instance)

        create_resource(
            kind=udp_service.kind,
            name=udp_service.name,
            namespace=udp_service.namespace,
            body=udp_service.body,
        )



        # Stunner UDP Route to the UDP Service

        udp_route = make_udp_route(instance)


        create_resource(
            kind=udp_route.kind,
            name=udp_route.name,
            namespace=udp_route.namespace,
            body=udp_route.body,
            # Custom fields is a dict of udp_route.group, udp_route.version, udp_route.plural
            custom_fields={
                'group': udp_route.group,
                'apiver': udp_route.apiver,
                'plural': udp_route.plural
            }
        )

        # # The TCP Ingress to which we're going to add load balancer paths
        

    


        ingress = KubernetesResource.objects.get(path='Ingress/user-containers/containers-ingress')

        ingress.api.add_path(
            f"/{instance.route}(/|$)(.*)",
            tcp_service.name,
            8080,
        )

        


@receiver(pre_delete, sender=Container)
def pre_delete(sender, instance:Container, **kwargs):
    return
    # Delete all dependent Kubernetes resources
    for kresource in instance.kresources.all():
        kresource.delete()
    
    ingress = KubernetesResource.objects.get(path='Ingress/user-containers/containers-ingress')
    retries = 20
    while retries > 0:
        try:
            ingress.api.remove_path(path=f"/{instance.route}(/|$)(.*)")
            break
        except Exception as ex:
            log.error(f"Failed to remove path {instance.route} from ingress {ingress}: {ex}")
            retries -= 1
            time.sleep(1)
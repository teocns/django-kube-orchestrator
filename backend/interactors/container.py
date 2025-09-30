
import os

from typing import TYPE_CHECKING
from backend.interactors.diskwriter import free_path

from backend.resources_factory.service import make_app_tpc_service, make_app_udp_service
from backend.resources_factory.udp_route import make_udp_route
from backend.resources_factory.jobs import make_delete_user_data_job

from backend.interactors.networking import get_nginx_ip
from lib.k8s.resource.kinds.pod import Pod


from backend.models.container.specs import ContainerSpecs
from backend.atomic.context import K8SAtomicOperationsContext
from backend.resources_factory.pod import make_app_pod

from .resource import create_resource


from django.conf import settings
import time
import logging

log = logging.getLogger(__name__)


from backend.models.container import Container
from backend.models.kubernetes_resource.model import KubernetesResource
if TYPE_CHECKING:
    from lib.k8s.resource.kinds.ingress import Ingress
    from lib.k8s.resource.kinds.service.service import Service






def create_container(
    route,
    cpu=None,
    memory=None,
    neko_admin_password="admin",
    neko_user_password="admin",
    tags=None,
    wait_for_running=True,
):
    """
    Create a container 
    """
    from backend.models.container import Container

    if route in settings.APP_RESERVED_ROUTES:
        raise ValueError(f"Route {route} is reserved")
    specs = ContainerSpecs.create(
        neko_admin_password=neko_admin_password,
        neko_user_password=neko_user_password,
        tags=tags,
        cpu=cpu,
        memory=memory
    )


    with K8SAtomicOperationsContext() as ctx:
        # Allocate ports for WebRTC, HTTP and DevTools
        instance = Container(
            route=route,
            specs=specs,
        )

        instance.save()

        


        tcp_service: Service = create_resource(
            make_app_tpc_service(instance),
            instance
        )

        udp_service = create_resource(
            make_app_udp_service(instance),
            instance
        )


        udp_route = make_udp_route(instance)
        
        create_resource(
            udp_route,
            instance,
            custom_fields={
                'group': udp_route.group,
                'apiver': udp_route.apiver,
                'plural': udp_route.plural
            }
        )

        
        
        ingress = KubernetesResource.objects.get(path=f'Ingress/{settings.APP_CONTAINERS_NAMESPACE}/containers-ingress')
        ingress_api: Ingress = ingress.api

        ingress_api.add_path(
            f"/{instance.route}(/|$)(.*)",
            tcp_service.name,
            8080,
        )        
        
        #allocate_path(f"/data/{instance.specs.identifier}",'neko')



        instance = start_container(instance, wait_for_running=wait_for_running,__atomic=False)



    return instance
    
def delete_container(instance: 'Container'):
    """
    Delete a container
    """
    with K8SAtomicOperationsContext() as ctx:
        #instance = Container.objects.select_for_update().get(id=instance.id)
        for kresource in instance.kresources.all():
            kresource.delete()
            
            
        ingress = KubernetesResource.objects.get(path=f'Ingress/{settings.APP_CONTAINERS_NAMESPACE}/containers-ingress')
        retries = 3
        while retries > 0:
            try:
                ingress.api.remove_path(path=f"/{instance.route}(/|$)(.*)")
                break
            except Exception as ex:
                log.error(f"Failed to remove path {instance.route} from ingress {ingress}: {ex}")
                retries -= 1
                time.sleep(1)

        instance.delete()


    job = make_delete_user_data_job(instance)
    job.create()
    
def start_container(
        instance: 'Container',
        *,
        wait_for_running=False,
        __atomic=True,
        **specs
    ):
    

    # Lock the resource
    def fn():
        obj = Container.objects.select_for_update().get(id=instance.id) if __atomic else instance

        if not obj.stopped:
            raise ValueError("Cannot start a container that is not stopped")
        
        # If a Pod with the same name already exists, wait until it is terminated
        pod = Pod(name=obj.specs.identifier, namespace=settings.APP_CONTAINERS_NAMESPACE)
        obj.specs.update_from_kwargs(**specs)
        obj.specs.validate()
        attempts = 200
        while attempts > 0:
            try:
                pod.read()
                log.info(f"Waiting for previous pod {pod.name} to be terminated")
                time.sleep(0.25)
            except Exception as ex:
                break
            # Create a POD 
        pod: Pod = create_resource(
            make_app_pod(obj),
            obj
        )
        
        # Wait until the Pod is Scheduled
        if wait_for_running:
            pod.wait_for_status("Running",timeout=30)
        obj.stopped = False
        obj.save()
        return obj
    if __atomic:
        with K8SAtomicOperationsContext() as ctx:
            return fn()
    return fn()

def stop_container(container: 'Container'):
    """
    "Stops" the container.
    In reality, this just deletes the related Pod

    Todo: move this to interactors
    """
    with K8SAtomicOperationsContext() as ctx:
        obj = Container.objects.select_for_update().get(id=container.id)
        if obj.stopped:
            raise ValueError("Cannot stop a container that is not running")
        
        pod = obj.kresources.filter(kind="Pod").first()
        pod.delete()
        obj.stopped = True
        obj.save()
        return obj
    




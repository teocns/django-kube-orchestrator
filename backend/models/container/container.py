from django.db import models

from backend.models.kubernetes_resource.model import KubernetesResource
from backend.resources_factory.pod import make_app_pod
from django.conf import settings
from backend.atomic.context import K8SAtomicOperationsContext
from backend.models.container.specs import ContainerSpecs
from picklefield import PickledObjectField





class Container(models.Model):

    """
    Container instances represents an allocated user space
    It's made of:

    - A Pod (Neko)
    - Two Services (TCP, UDP)
    - Modification of the NGINX Ingress Controller
    """
    # UUID 
    id = models.AutoField(primary_key=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    image: str = models.CharField(max_length=255,default='default')

    kresources = models.ManyToManyField('KubernetesResource', related_name='containers')

    route: str = models.CharField(max_length=32,unique=True)

    stopped = models.BooleanField(default=True)

    specs: ContainerSpecs = PickledObjectField()    

    @property
    def users_count(self):
        """
        Returns the number of maximum users that can connect to the container
        """
        return getattr(self,'_users_count',0) or 20


    def validate(self):
        self.validate_route()
        self.specs.validate()

    def validate_route(self):
        """
        Validates the route with the following rules:

        - Can contain no slashes
        - Can contain only alphanumeric characters
        - Can contain only dashes (hyphens)
        """
        import re
        if '/' in self.route:
            raise ValueError("Route cannot contain slashes")

        if not re.match(r'^[a-zA-Z0-9-]+$', self.route):
            raise ValueError("Route can only contain alphanumeric characters and dashes")

        return True


    def delete(self,*args,**kwargs):
        with K8SAtomicOperationsContext() as ctx:
            super().delete(*args,**kwargs)

    def save(self,*args,**kwargs):
        # Force the initiation of a managed Kubernetes Atomic Context
        # This will ensure that all signals operations are atomic
        self.validate()

        with K8SAtomicOperationsContext() as ctx:
            super().save(*args,**kwargs)

    def stop(self):
        """
        "Stops" the container.
        In reality, this just deletes the related Pod

        Todo: move this to interactors
        """
        with K8SAtomicOperationsContext() as ctx:
            obj = Container.objects.select_for_update().get(id=self.id)
            if self.stopped:
                raise ValueError("Cannot stop a container that is not running")
            pod = obj.kresources.filter(kind="Pod").first()
            pod.delete()
            obj.stopped = True
            obj.save()
            return obj

                
                

    def start(self):
        """
        "Starts" the container by re-creating the "Pod" resource
        Assumes that all the other services were left intact.

        Todo: move this to interactors
        """
        create_resource = lambda *args,**kwargs: self.kresources.add(KubernetesResource.objects.create(*args,**kwargs))

        with K8SAtomicOperationsContext() as ctx:
            # Lock the resource
            obj = Container.objects.select_for_update().get(id=self.id)
            if not self.stopped:
                raise ValueError("Cannot start a container that is not stopped")
            pvc = obj.kresources.filter(kind="PersistentVolumeClaim").first()
            pod = make_app_pod(obj,pvc)
            create_resource(
                kind=pod.kind,
                name=pod.name,
                namespace=pod.namespace,
                body=pod.body
            )
            obj.stopped = False
            obj.save()
            return obj


    
    def __repr__(self) -> str:
        return '<Container %s /%s %s>' % (self.id,self.route, self.specs.identifier)
    

    @property
    def exists(self):
        return self.pk is not None
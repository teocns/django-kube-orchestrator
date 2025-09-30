
from typing import TYPE_CHECKING
import uuid
from django.db import models
from picklefield import PickledObjectField




if TYPE_CHECKING:
    from lib.k8s.resource.operation.operation import ResourceOperation
    from backend.models.kubernetes_resource.model import KubernetesResource





class KubernetesResourceVersion(models.Model):
    
    """History model."""
    id = models.AutoField(primary_key=True)

    resource: 'KubernetesResource' = models.ForeignKey(
        "KubernetesResource",
        on_delete=models.CASCADE,
        related_name="_versions",
    )
    
    version = models.CharField(max_length=36)

    action = models.CharField(max_length=255,default=None)

    created_at = models.DateTimeField(auto_now_add=True)

    body = PickledObjectField()

    previous = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        related_name="next",
        null=True,
        blank=True,
    )


    __sender: 'ResourceOperation'

    @property
    def sender(self) -> 'ResourceOperation':
        return self.__sender

    def set_sender(self, sender: 'ResourceOperation'):
        self.__sender = sender


    def save(self, *args, operation:'ResourceOperation'=None, **kwargs):
        self.set_sender(operation)
        super().save(*args, **kwargs)
    
    class Meta:
        unique_together = ("resource", "version")

    def __str__(self):
        return f"{self.version}"
    
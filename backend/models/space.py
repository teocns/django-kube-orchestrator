# Django model
from django.db import models
import uuid


class Space(models.Model):
    """
    A space is a container state that is persisted and can assigned to any container instance
    Think of user sessions (browsing data, etc)
    """
    # UUID 
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    name = models.CharField(max_length=255)

    route = models.CharField(max_length=32)

    max_users_count = models.IntegerField(default=5)

from ..serializers.space import SpaceSerializer




    
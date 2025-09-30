from rest_framework import serializers

# Django model
from django.db import models
import uuid

from backend.models.space import Space


import logging

log = logging.getLogger(__name__)




class SpaceSerializer(serializers.Serializer):
    """
    The serialzier used to create and update spaces
    """
    name = serializers.CharField(max_length=255)

    route = serializers.CharField(max_length=32)

    launch_container = serializers.BooleanField(default=True)




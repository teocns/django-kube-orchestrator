
from django.contrib.auth.models import User
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import serializers
from backend.models.kubernetes_resource import KubernetesResource
from django.shortcuts import get_object_or_404
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from backend.models.kubernetes_resource.version import KubernetesResourceVersion

class KubernetesResourceVersionSerializer(serializers.Serializer):
    model = KubernetesResourceVersion

    def to_representation(self, instance: KubernetesResourceVersion):
        return instance.body.to_dict()

class KubernetesResourceSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = KubernetesResource
        fields = ['id','kind','name','namespace','immutable']

class KubernetesResourceDetailSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = KubernetesResource
        fields = ['id','kind','name','namespace','immutable', 'version']
    
    version = KubernetesResourceVersionSerializer()


class KubernetesResourcesViewSet(viewsets.ModelViewSet):
    """
    A viewset that provides the standard actions
    """
    permission_classes = [IsAuthenticated]
    queryset = KubernetesResource.objects.all()
    serializer_class = KubernetesResourceSerializer

    



    # def list(self, request, *args, **kwargs):
    #     return super().list(request, *args, **kwargs)


    # Allow to retrieve a single item
    def retrieve(self, request, *args, **kwargs):
        # Also add the "version" field. This is a custom field that is not part of the model, but the model has this property defined which points to the related manager
        instance = self.get_object()
        serializer = KubernetesResourceDetailSerializer(instance=instance, context={'request': request})
        return Response(serializer.data)
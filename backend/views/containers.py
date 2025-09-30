
from django.contrib.auth.models import User
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from rest_framework import serializers
from lib.utils.obj import is_flat_dict
from backend.interactors.container import delete_container, start_container, stop_container
from backend.interactors.container import create_container
from backend.interactors.networking import get_nginx_ip
from backend.models.container import Container
from django.shortcuts import get_object_or_404
from rest_framework.decorators import action

import logging

log = logging.getLogger(__name__)




class ContainerSpecsField(serializers.JSONField):
    attr: str

    def __init__(self, attr, **kwargs):
        self.attr = attr
        super().__init__(**kwargs)

    def get_attribute(self, instance):
        return getattr(instance.specs, self.attr,None)
    

class ContainerSerializer(serializers.HyperlinkedModelSerializer):
    

    app_url = serializers.SerializerMethodField()
    neko_admin_password = ContainerSpecsField("neko_user_password",required=False,default='admin')
    neko_user_password = ContainerSpecsField("neko_admin_password",required=False,default='user')
    cpu = ContainerSpecsField("cpu",required=False)
    memory = ContainerSpecsField("memory",required=False)
    wait_for_running = serializers.BooleanField(default=False,write_only=True,)
    tags = ContainerSpecsField("tags",required=False)

    class Meta:
        model = Container
        fields = ['route','created_at','updated_at','app_url','stopped', 'cpu', 'memory', 'neko_user_password', 'neko_admin_password','wait_for_running', 'tags']
        read_only_fields = ['app_url','neko_user_password', 'neko_admin_password']


    def create(self, validated_data:dict):
        return create_container(
            route=validated_data.pop('route'),
            cpu=validated_data.pop('cpu',None),
            memory=validated_data.pop('memory',None),
            wait_for_running=validated_data.pop('wait_for_running',True),
            neko_admin_password=validated_data.pop('neko_admin_password','admin'),
            neko_user_password=validated_data.pop('neko_user_password','user'),
            tags=validated_data.pop('tags',None),
        )

    def get_app_url(self, obj: 'Container'):

        """
        Get the WebRTC endpoint for a container
        """
        if obj.stopped:
            return None
        
        ip = get_nginx_ip()

        return f"http://{ip}/{obj.route}/"


class ContainerStartSerializer(ContainerSerializer):

    neko_admin_password = ContainerSpecsField("neko_user_password",required=False)
    neko_user_password = ContainerSpecsField("neko_admin_password",required=False)
    class Meta:
        model = Container
        fields = ['cpu', 'memory', 'neko_user_password', 'neko_admin_password','wait_for_running', 'tags']

class ContainerViewSet(viewsets.ModelViewSet):
    """
    A viewset that provides the standard actions
    """
    permission_classes = [IsAuthenticated]
    queryset = Container.objects.all()
    serializer_class = ContainerSerializer

    


    def get_serializer_context(self):
        context = super().get_serializer_context()
        context.update({'request': self.request})
        return context
    

    def get_object(self):
        return get_object_or_404(self.get_queryset(), route=self.kwargs['pk'])
    


    def destroy(self, request, *args, **kwargs):
        delete_container(self.get_object())
        return Response(status=status.HTTP_204_NO_CONTENT)


    # Allow to retrieve a single item
    def retrieve(self, request, *args, **kwargs):
        # Also add the "version" field. This is a custom field that is not part of the model, but the model has this property defined which points to the related manager
        instance: Container = self.get_object()
        serializer = ContainerSerializer(instance=instance, context={'request': request, 'view': self})
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def stop(self, request, *args, **kwargs):
        """
        Stops a container
        """
        instance: Container = self.get_object()
        instance = stop_container(instance)
        serializer = ContainerSerializer(instance=instance, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def start(self, request, *args, **kwargs):
        """
        Starts a container
        """
        instance: Container = self.get_object()
        data = request.data
        cont_serializer = ContainerStartSerializer(data=data, context={'request': request})
        cont_serializer.is_valid(raise_exception=True)
        instance = start_container(instance,**cont_serializer.validated_data)
        serializer = ContainerSerializer(instance=instance, context={'request': request})
        return Response(serializer.data)
    


    # @action(detail=True, methods=['get'])
    # def resources(self, request, *args, **kwargs):
    #     """
    #     Returns the state of a container
    #     """
    #     instance: Container = self.get_object()
    #     if not instance:
    #         return Response(status=status.HTTP_404_NOT_FOUND)
    #     #pod = instance.kresources.filter(kind="Pod").first()
    #     _ret = {}
    #     for resource in instance.kresources.all():
    #         # Execute concurrently
    #         resource.api.read()
    #         _ret[resource.path] = resource.api.body.to_dict()
    #     return Response(_ret)
    
    @action(detail=True, methods=['get'])
    def status(self, request, *args, **kwargs):
        """
        Returns the state of a container
        """
        instance: Container = get_object_or_404(self.get_queryset(), route=self.kwargs['pk'])
        if not instance:
            return Response(status=status.HTTP_404_NOT_FOUND)
        elif instance.stopped:
            return Response(status=status.HTTP_406_NOT_ACCEPTABLE, data={"status": "stopped"})
        #pod = instance.kresources.filter(kind="Pod").first()
        pod = instance.kresources.filter(kind="Pod").first()
            # Execute concurrently
        pod.api.read()
        return Response(pod.api.body.status.to_dict())

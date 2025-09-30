
# from django.http import JsonResponse
# from rest_framework import viewsets, serializers
# from rest_framework.decorators import action
# from backend.models.space import Space

# import logging


# log = logging.getLogger(__name__)

# # Serializer
# class SpaceSerializer(serializers.HyperlinkedModelSerializer):
#     class Meta:
#         model = Space
#         fields = ['id', 'name', 'route']


# class SpaceViewSet(viewsets.ModelViewSet):
#     """
#     API endpoint that allows users to be viewed or edited.
#     """
#     queryset = Space.objects.all()
#     serializer_class = SpaceSerializer

    
#     def create(self,request):
#         log.info("Creating space")
#         return JsonResponse({"message": "Space created"})
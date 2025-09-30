from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from backend.models.space import Space, SpaceSerializer




from django.http import JsonResponse
from rest_framework import status, viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.decorators import action
from backend.models.space import Space, SpaceSerializer

import logging


log = logging.getLogger(__name__)




class SpaceViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows users to be viewed or edited.
    """
    queryset = Space.objects.all()

    serializer_class = SpaceSerializer


    # CRUD methods already implemented


    def create(self,request):
        # Validate with serializer
        serializer = SpaceSerializer(data=request.data)
        if serializer.is_valid():
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
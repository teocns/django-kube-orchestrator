from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from rest_framework import serializers
import logging


log = logging.getLogger(__name__)

def handler(exc, context):
    # Call REST framework's default exception handler first,
    # to get the standard error response.
    response = exception_handler(exc, context)
    
    log.info("Exception class type: %s", type(exc))
    # If it's a validation exception, return a 400
    if isinstance(exc, serializers.ValidationError):
        # Flat down exc.detail
        detail = ""
        for key in exc.detail:
            detail += f"{key}: {exc.detail[key][0]}"
        response = Response({'type':'validation', 'detail': 'Validation error', 'message': detail}, status=status.HTTP_400_BAD_REQUEST)
        #response = Response({'type':'validation', 'detail': 'Validation error', 'message': exc.detail}, status=status.HTTP_400_BAD_REQUEST)
    elif isinstance(exc, ValueError):
        response = Response({'type':'validation', 'detail': 'Validation error', 'message': str(exc)}, status=status.HTTP_400_BAD_REQUEST)
    # If the exception is unmanaged, return a 500
    elif response is None:
        response = Response({'type':'internal', 'detail': 'Internal server error', 'message': str(exc)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return response
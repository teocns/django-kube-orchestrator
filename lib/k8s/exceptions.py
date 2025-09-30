from .client import client, v1_core, v1_net






class ResourceNotFound(client.ApiException):
    """Exception raised when a resource is not found.

    Attributes:
        message -- explanation of the error
    """
    pass
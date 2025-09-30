from .kinds import *
from .resource import Resource



def resource_cls_by_class(kind,):
    if kind == "Service":
        return Service
    elif kind == "Pod":
        return Pod
    elif kind == "Namespace":
        return Namespace
    elif kind == "Ingress":
        return Ingress
    elif kind == "PersistentVolumeClaim":
        return PersistentVolumeClaim
    elif kind == 'UDPRoute':
        return Custom
    else:
        raise Exception("Unknown kind: %s" % kind)
        return Resource
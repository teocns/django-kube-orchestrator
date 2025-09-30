
import os

from typing import TYPE_CHECKING

from backend.resources_factory.service import make_app_tpc_service, make_app_udp_service
from backend.resources_factory.udp_route import make_udp_route

from backend.interactors.networking import get_nginx_ip

from .resource import create_resource





from django.conf import settings
import time
import logging

log = logging.getLogger(__name__)


from backend.models.container import Container
from backend.models.kubernetes_resource.model import KubernetesResource
if TYPE_CHECKING:
    from lib.k8s.resource.kinds.ingress import Ingress
    from lib.k8s.resource.kinds.service.service import Service




def allocate_path(path:str, owner: str):
    pod = KubernetesResource.objects.get(path=f'Pod/{settings.APP_CONTAINERS_NAMESPACE}/diskwriter')

    pod.api.exec(f"mkdir -p {path} && chown -R {owner}:{owner} {path} && chmod u+rwX {path}")


def free_path(path:str):
    
    pod = KubernetesResource.objects.get(path=f'Pod/{settings.APP_CONTAINERS_NAMESPACE}/diskwriter')

    pod.api.exec(f"rm -rf {path}")
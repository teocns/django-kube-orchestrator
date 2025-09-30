



from lib.cache import cache
from lib.k8s.client import v1_core
from django.conf import settings

import logging 


log = logging.getLogger(__name__)

def bootstrap_stun_servers_ip():
    if settings.STUNNER_IP:
        ip_address = settings.STUNNER_IP
    else:
        namespace = "stunner"
        service_name = "udp-gateway"

        # Get the service object
        service = v1_core.read_namespaced_service(service_name, namespace)

        # Get the IP address of the load balancer
        ip_address = service.status.load_balancer.ingress[0].ip

        assert ip_address, "No IP address found for service %s" % service_name
    cache.set("ice_servers_ip_address", ip_address)

def bootstrap_nginx_ip():

    if settings.NGINX_IP:
        ip_address = settings.NGINX_IP
    else:
        # Get the IP Address of the container's ingress
        namespace = 'ingress-nginx'
        service_name = "ingress-nginx-controller"

        # Get the service object
        service = v1_core.read_namespaced_service(service_name, namespace)

        # Get the IP address of the load balancer
        ip_address = service.status.load_balancer.ingress[0].ip

        assert ip_address, "No IP address found for service %s" % service_name

    cache.set("nginx_ip_address", ip_address)

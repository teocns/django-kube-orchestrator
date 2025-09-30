



from lib.cache import cache
from lib.k8s.client import v1_core
from django.conf import settings

def cache_stunner_ip():

        
    namespace = "stunner"
    service_name = "udp-gateway"

    # Get the service object
    service = v1_core.read_namespaced_service(service_name, namespace)

    # Get the IP address of the load balancer
    ip_address = service.status.load_balancer.ingress[0].ip

    assert ip_address, "No IP address found for service %s" % service_name

    cache.set("stunner_ip", ip_address)

def get_stunner_ip():
    """
    Get the IP of the stunner service
    """
    from lib.cache import cache

    ip = cache.get("stunner_ip").decode("utf-8")

    return ip




def cache_nginx_ip():
      # Get the IP Address of the container's ingress
    namespace = 'ingress-nginx'
    service_name = "ingress-nginx-controller"

    # Get the service object
    service = v1_core.read_namespaced_service(service_name, namespace)

    # Get the IP address of the load balancer
    ip_address = service.status.load_balancer.ingress[0].ip

    assert ip_address, "No IP address found for service %s" % service_name

    cache.set("nginx_ip_address", ip_address)

def get_nginx_ip():
    
    from lib.cache import cache

    ip = cache.get("nginx_ip_address").decode("utf-8")

    return ip
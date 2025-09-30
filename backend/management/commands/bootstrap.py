from django.core.management.base import BaseCommand





from .bootstrap_lib.namespaces import bootstrap_namespaces
from .bootstrap_lib.pvc import bootstrap_main_pvc
from .bootstrap_lib.ingress import bootstrap_containers_ingress
from .bootstrap_lib.ips import bootstrap_nginx_ip, bootstrap_stun_servers_ip
from .bootstrap_lib.diskwriter import bootstrap_diskwriter
from lib.cache.redis import redis_client



def bootstrap_resources():
    """
    Create all KubernetesResource entities that are required for the application to work
    """
    #redis_client.flushall()

    
    bootstrap_namespaces()
    bootstrap_main_pvc()
    bootstrap_containers_ingress()
    bootstrap_stun_servers_ip()
    bootstrap_nginx_ip()
    #bootstrap_diskwriter()

    
    # # Use a redis pipleine instead
    # with redis_client.pipeline() as pipe:
    #     for port in range(30001, 32767-1):
    #         pipe.lpush("ports", port)
    #     pipe.execute()

class Command(BaseCommand):
    name= 'bootstrap'

    def handle(self, *args, **options):
        bootstrap_resources()
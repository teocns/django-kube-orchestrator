from backend.models import KubernetesResource
from django.conf import settings
from django.db.utils import IntegrityError
import logging


log = logging.getLogger(__name__)



def bootstrap_containers_ingress():
    log.info('Bootstrapping ingresses')


    # Nginx controller
    res = KubernetesResource(
        kind='Ingress',
        namespace=settings.APP_CONTAINERS_NAMESPACE,
        name="containers-ingress",
        immutable=True,
    )

    try:
        res.save(create_remote=False)
    except IntegrityError as ex:
        log.error(ex)



    assert KubernetesResource.objects.get(path=f'Ingress/{settings.APP_CONTAINERS_NAMESPACE}/containers-ingress') is not None
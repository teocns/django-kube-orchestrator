from backend.models import KubernetesResource
from django.conf import settings
import logging
from django.db.utils import IntegrityError

log = logging.getLogger(__name__)



def bootstrap_namespaces():
    """Bootstrap the namespace."""
    log.info('Bootstrapping required namespaces')

    res = KubernetesResource(
        name=settings.APP_CONTAINERS_NAMESPACE,
        kind='Namespace',
        immutable=True
    )

    
    try:
        res.save(create_remote=False)
    # Catch duplicate
    except IntegrityError as ex:
        log.error(ex)

    assert KubernetesResource.objects.get(path=f'Namespace/{settings.APP_CONTAINERS_NAMESPACE}') is not None
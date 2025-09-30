from backend.models import KubernetesResource
from django.conf import settings
from django.db.utils import IntegrityError
import logging


log = logging.getLogger(__name__)



def bootstrap_main_pvc():
    log.info('Bootstrapping PVC')


    # Nginx controller
    res = KubernetesResource(
        kind='PersistentVolumeClaim',
        namespace=settings.APP_CONTAINERS_NAMESPACE,
        name="pvc-main",
        immutable=True,
    )

    try:
        res.save(create_remote=False)
    except IntegrityError as ex:
        log.error(ex)


    res = KubernetesResource.objects.get(path=f'PersistentVolumeClaim/{settings.APP_CONTAINERS_NAMESPACE}/pvc-main') 
    assert res is not None
    res.api.read()
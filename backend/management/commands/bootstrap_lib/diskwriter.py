from backend.models import KubernetesResource
from django.conf import settings
from django.db.utils import IntegrityError
import logging


log = logging.getLogger(__name__)



def bootstrap_diskwriter():

    # Nginx controller
    res = KubernetesResource(
        kind='Pod',
        namespace=settings.APP_CONTAINERS_NAMESPACE,
        name="diskwriter",
        immutable=True,
    )

    try:
        res.save(create_remote=False)
    except IntegrityError as ex:
        log.error(ex)


    res = KubernetesResource.objects.get(path=f'Pod/{settings.APP_CONTAINERS_NAMESPACE}/diskwriter') 
    assert res is not None
    res.api.read()
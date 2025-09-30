from typing import TYPE_CHECKING
from unicodedata import name
from lib.k8s.client import v1_net, client, v1_custom


import logging
from lib.k8s.resource.operation.handler.adapters.patch.patch import PatchOperationAdapter

from lib.k8s.resource.operation.operation import ResourceOperation


logger = logging.getLogger(__name__)

if TYPE_CHECKING:
    from lib.k8s.resource.kinds.custom import Custom


class CustomOperations:
    
    @staticmethod
    def create(
        cls: 'Custom',
        body: dict,
    ):
        _create_body = body.to_dict() if hasattr(body, 'to_dict') else body
        return cls.operation(
            v1_custom.create_namespaced_custom_object,
            group=cls.group,
            version=cls.apiver,
            namespace=cls.namespace,
            plural=cls.plural,
            body=_create_body,
        )

    @staticmethod
    def delete(cls: 'Custom'):
        return cls.operation(
            v1_custom.delete_namespaced_custom_object,
            group=cls.group,
            version=cls.apiver,
            namespace=cls.namespace,
            plural=cls.plural,
            name=cls.name,
        )
    @staticmethod
    def read(cls: 'Custom'):
        return cls.operation(
            v1_custom.get_namespaced_custom_object,
            group=cls.group,
            version=cls.apiver,
            namespace=cls.namespace,
            plural=cls.plural,
            name=cls.name,
        )

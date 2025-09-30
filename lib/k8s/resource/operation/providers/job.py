from typing import TYPE_CHECKING

from lib.k8s.client import v1_batch, client

from .interface import IResourceOperationProvider


import logging

logger = logging.getLogger(__name__)

if TYPE_CHECKING:
    from lib.k8s.resource.kinds import Job # noqa: F401


class JobOperations(IResourceOperationProvider):

    @staticmethod
    def create(
        cls: 'Job',
        body: client.V1Job,
    ):
        return cls.operation(
            v1_batch.create_namespaced_job,
            namespace=cls.namespace,
            body=body,
        )


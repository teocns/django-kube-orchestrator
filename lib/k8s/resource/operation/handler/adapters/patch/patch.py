import time


import itertools
from typing import List
import uuid
from lib.k8s.resource.operation.exceptions import RollbackException

# from lib.k8s.resource.operation.adapters.base import BaseOperationAdapter


from lib.k8s.resource.operation.handler.adapters.base import BaseOperationAdapter

from jsonpatch import JsonPointer

from lib.k8s.resource.operation.handler.adapters.patch.entry import PatchOperationEntry, PatchOperationEntryDict
from lib.k8s.utils.lock import KubernetesResourceLock


class PatchOperationAdapter(BaseOperationAdapter):
    """
    JSON Patch operation adapter


    - Perform ADD/REMOVE/PATCH operations on a resource using JSONPath-like strings
    - Provide operations reversals

    """

    patch_ops: List[PatchOperationEntry]

    def execute(self, *args, **kwargs):
        self.operation.body.append(self._make_version_op(str(uuid.uuid4())))
        return super().execute(*args, **kwargs)

    def _make_version_op(self, version):
        """
        Make a PatchOperationEntryDict that updates the annotations with the version
        """
        return PatchOperationEntryDict(
            #operation=self,
            op="add",
            path="/metadata/labels",
            value={
                "version": str(version),
            },
        )

    def _make_rollback_op(self):
        return [op.revert() for op in self.patch_ops]

    @property
    def op_body(self):
        """
        Returns the body of the operation
        """
        return self.operation.body

    def get_patched_content_path(self):
        """
        Retrieves the real path of the content that was patched
        """
        path = self.op_body["path"]
        lookup_value = self.op_body["value"]
        target = JsonPointer(pointer=path).resolve()

        # If it's a list...
        if getattr(target, "list_", False):
            for item in target.list_:
                if item == lookup_value:
                    return target.list_.index(item)
        else:
            return path

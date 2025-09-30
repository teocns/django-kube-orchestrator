from kubernetes.stream import stream
from lib.k8s.client import client, v1_core
from ..resource import Resource



import logging


log = logging.getLogger(__name__)


class Pod(
    Resource,
):

    kind: str = "Pod"
    body: client.V1Pod


    def __init__(self, name=None, namespace='default', body:client.V1Pod =None, **kwargs) -> None:
        super().__init__(body=body, name=name, namespace=namespace, **kwargs)


    

    def exec(self,*cmds):
        """
        Executes a command in the pod
        Returns a string response

        In [11]: pod.exec("whoami") # Equivalent to ["/bin/sh","-c","whoami"]
        Out[11]: 'root\n'
        """
        cmds = list(cmds)
        base_cmd = ["/bin/sh", "-c"]
        resp = stream(v1_core.connect_get_namespaced_pod_exec,
            self.name,
            self.namespace,
            command=base_cmd + cmds,
            stderr=True, stdin=False,
            stdout=True, tty=False
        )
        return resp
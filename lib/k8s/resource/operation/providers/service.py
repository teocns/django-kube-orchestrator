from typing import TYPE_CHECKING
from lib.k8s.utils.resource import validate_resource_name
from lib.k8s.client import v1_core, client
from lib.k8s.resource.operation.operation import ResourceOperation

from .interface import IResourceOperationProvider
if TYPE_CHECKING:
    from lib.k8s.resource.kinds.service.service import Service

class ServiceOperations(IResourceOperationProvider):

    @staticmethod
    def create(
        cls: 'Service',
        body: client.V1Service,
        # *,
        # name,
        # namespace,
        # type='ClusterIP',
        # selector={},
        # labels={},
        # ports=()
    ) -> ResourceOperation:

        # if type != 'LoadBalancer' and type != 'ClusterIP' and type != 'NodePort':
        #     raise ValueError('Invalid service type. Must be one of LoadBalancer, ClusterIP, NodePort')


        # if not validate_resource_name(name):
        #     raise ValueError('Invalid service name. Must be a valid DNS-1123 subdomain')

        # if not validate_resource_name(namespace):
        #     raise ValueError('Invalid namespace name. Must be a valid DNS-1123 subdomain')

        # if not isinstance(labels, dict):
        #     raise ValueError('Labels must be a dict')
        
        # if not isinstance(selector, dict):
        #     raise ValueError('Selector must be a dict')

        # def serialize_port(_port: 'ServicePort'):
        #     return client.V1ServicePort(
        #         port=_port.get('port'),
        #         target_port=_port.get('target_port'),
        #         protocol=_port.get('protocol'),
        #         node_port=_port.get('node_port'),
        #         name=_port.get('name')
        #     )



        # return ResourceOperation(
        #     v1.create_namespaced_service,
        #     namespace=namespace,
        #     body=client.V1Service(
        #         metadata=client.V1ObjectMeta(
        #             name=name,
        #             namespace=namespace,
        #             labels=labels,
        #         ),
        #         spec=client.V1ServiceSpec(
        #             type=type,
        #             selector=selector,
        #             ports=tuple(map(serialize_port, ports))
        #         )
        #     ),
        #     rollback=ResourceOperation(
        #         v1.delete_namespaced_service,
        #         name=name,
        #         namespace=namespace
        #     )
        # )


        return cls.operation(
            v1_core.create_namespaced_service,
            namespace=cls.namespace,
            body= body,
        )

    
    @staticmethod
    def update( 
        cls: 'Service',
        body: client.V1Service,
    ):

        # if type != 'LoadBalancer' and type != 'ClusterIP' and type != 'NodePort':
        #     raise ValueError('Invalid service type. Must be one of LoadBalancer, ClusterIP, NodePort')


        # if not validate_resource_name(name):
        #     raise ValueError('Invalid service name. Must be a valid DNS-1123 subdomain')

        # if not validate_resource_name(namespace):
        #     raise ValueError('Invalid namespace name. Must be a valid DNS-1123 subdomain')

        # if not isinstance(labels, dict):
        #     raise ValueError('Labels must be a dict')
        
        # if not isinstance(selector, dict):
        #     raise ValueError('Selector must be a dict')

        # def serialize_port(_port: 'ServicePort'):
        #     return client.V1ServicePort(
        #         port=_port.get('port'),
        #         target_port=_port.get('target_port'),
        #         protocol=_port.get('protocol'),
        #         node_port=_port.get('node_port'),
        #         name=_port.get('name')
        #     )



        # return ResourceOperation(
        #     v1.create_namespaced_service,
        #     namespace=namespace,
        #     body=client.V1Service(
        #         metadata=client.V1ObjectMeta(
        #             name=name,
        #             namespace=namespace,
        #             labels=labels,
        #         ),
        #         spec=client.V1ServiceSpec(
        #             type=type,
        #             selector=selector,
        #             ports=tuple(map(serialize_port, ports))
        #         )
        #     ),
        #     rollback=ResourceOperation(
        #         v1.delete_namespaced_service,
        #         name=name,
        #         namespace=namespace
        #     )
        # )


        return cls.operation(
            v1_core.patch_namespaced_service,
            namespace=cls.namespace,
            name=cls.name,
            body=body,
        )

    @staticmethod
    def delete(cls: 'Service'):
        return cls.operation(
            v1_core.delete_namespaced_service,
            name=cls.name,
            namespace=cls.namespace
        )

    @staticmethod
    def read(cls: 'Service'):
        return cls.operation(
            v1_core.read_namespaced_service,
            name=cls.name,
            namespace=cls.namespace
        )

    @staticmethod
    def replace(cls, body):
        return cls.operation(
            v1_core.replace_namespaced_service,
            name=cls.name,
            namespace=cls.namespace,
            body=body,
        )
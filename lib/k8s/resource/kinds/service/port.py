



from typing import TypedDict


class ServicePort(TypedDict, total=False):
    port: int
    target_port: int
    protocol: str
    node_port: int
    name: str



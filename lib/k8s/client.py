# Kubernetes API client
from kubernetes import client, config


config.load_kube_config()




v1_core = client.CoreV1Api()

v1_net = client.NetworkingV1Api()

v1_custom = client.CustomObjectsApi()

v1_storage = client.StorageV1Api()


v1_batch = client.BatchV1Api()




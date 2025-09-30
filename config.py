import os

IS_KUBERENETES_POD = os.getenv('KUBERNETES_SERVICE_HOST') is not None
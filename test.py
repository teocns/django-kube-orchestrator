from lib.k8s.resource import PersistentVolumeClaim




res = PersistentVolumeClaim(
    body={
        "kind": "PersistentVolumeClaim",
        "apiVersion": "v1",
        "metadata": {
            "name": "test-pvcs",
            "namespace": "default",
            "annotations": {
                "volume.beta.kubernetes.io/storage-provisioner": "disk.csi.azure.com",
                "volume.kubernetes.io/storage-provisioner": "disk.csi.azure.com"
            },
            "finalizers": [
                "kubernetes.io/pvc-protection"
            ],
        },
        "spec": {
            "accessModes": [
                "ReadWriteOnce"
            ],
            "resources": {
                "requests": {
                    "storage": "5Gi"
                }
            },
            "storageClassName": "gp2-retain-azure",
            "volumeMode": "Filesystem"
        },
    }
)
breakpoint()
res.create()
res.wait_for_bound()

breakpoint()
body = {
    "api_version": "networking.k8s.io/v1",
    "kind": "Ingress",
    "metadata": {
        "annotations": {
            "kubectl.kubernetes.io/last-applied-configuration": '{"apiVersion":"networking.k8s.io/v1","kind":"Ingress","metadata":{"annotations":{},"name":"bogus-ingress","namespace":"default"},"spec":{"rules":[{"http":{"paths":[{"backend":{"service":{"name":"bogus-1-tcp","port":{"number":8080}}},"path":"/1(/|$)(.*)","pathType":"Prefix"},{"backend":{"service":{"name":"bogus-2-tcp","port":{"number":8080}}},"path":"/2(/|$)(.*)","pathType":"Prefix"}]}}]}}\n'
        },
        "deletion_grace_period_seconds": None,
        "deletion_timestamp": None,
        "finalizers": None,
        "generate_name": None,
        "generation": 1,
        "labels": None,
        "managed_fields": [
            {
                "api_version": "networking.k8s.io/v1",
                "fields_type": "FieldsV1",
                "fields_v1": {
                    "f:metadata": {
                        "f:annotations": {
                            ".": {},
                            "f:kubectl.kubernetes.io/last-applied-configuration": {},
                        }
                    },
                    "f:spec": {"f:rules": {}},
                },
                "manager": "kubectl-client-side-apply",
                "operation": "Update",
                "subresource": None,
            }
        ],
        "name": "bogus-ingress",
        "namespace": "default",
        "owner_references": None,
        "resource_version": "1857420",
        "self_link": None,
        "uid": "cafe3eca-b596-4e48-a6af-bfa4517845e5",
    },
    "spec": {
        "default_backend": None,
        "ingress_class_name": None,
        "rules": [
            {
                "host": None,
                "http": {
                    "paths": [
                        {
                            "backend": {
                                "resource": None,
                                "service": {
                                    "name": "bogus-1-tcp",
                                    "port": {"name": None, "number": 8080},
                                },
                            },
                            "path": "/1(/|$)(.*)",
                            "path_type": "Prefix",
                        },
                        {
                            "backend": {
                                "resource": None,
                                "service": {
                                    "name": "bogus-2-tcp",
                                    "port": {"name": None, "number": 8080},
                                },
                            },
                            "path": "/2(/|$)(.*)",
                            "path_type": "Prefix",
                        },
                    ]
                },
            }
        ],
        "tls": None,
    },
    "status": {"load_balancer": {"ingress": None}},
}

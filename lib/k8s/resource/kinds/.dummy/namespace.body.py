a = {
    "api_version": "v1",
    "kind": "Namespace",
    "metadata": {
        "annotations": None,
        "creation_timestamp": datetime.datetime(
            2022, 12, 16, 22, 39, 52, tzinfo=tzlocal()
        ),
        "deletion_grace_period_seconds": None,
        "deletion_timestamp": None,
        "finalizers": None,
        "generate_name": None,
        "generation": None,
        "labels": {
            "kubernetes.io/metadata.name": "integration-tests-kresource-creation"
        },
        "managed_fields": [
            {
                "api_version": "v1",
                "fields_type": "FieldsV1",
                "fields_v1": {
                    "f:metadata": {
                        "f:labels": {".": {}, "f:kubernetes.io/metadata.name": {}}
                    }
                },
                "manager": "OpenAPI-Generator",
                "operation": "Update",
                "subresource": None,
                "time": datetime.datetime(2022, 12, 16, 22, 39, 52, tzinfo=tzlocal()),
            }
        ],
        "name": "integration-tests-kresource-creation",
        "namespace": None,
        "owner_references": None,
        "resource_version": "1145100",
        "self_link": None,
        "uid": "1d2cd8e9-1b34-4f44-9cd0-c68585f39d64",
    },
    "spec": {"finalizers": ["kubernetes"]},
    "status": {"conditions": None, "phase": "Active"},
}

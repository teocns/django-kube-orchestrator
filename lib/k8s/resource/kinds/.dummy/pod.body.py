import datetime


body = {
    "api_version": "v1",
    "kind": "Pod",
    "metadata": {
        "annotations": None,
        "deletion_grace_period_seconds": None,
        "deletion_timestamp": None,
        "finalizers": None,
        "generate_name": None,
        "generation": None,
        "labels": None,
        "managed_fields": [
            {
                "api_version": "v1",
                "fields_type": "FieldsV1",
                "fields_v1": {
                    "f:spec": {
                        "f:containers": {
                            'k:{"name":"integration-test-nginx"}': {
                                ".": {},
                                "f:image": {},
                                "f:imagePullPolicy": {},
                                "f:name": {},
                                "f:ports": {
                                    ".": {},
                                    'k:{"containerPort":80,"protocol":"TCP"}': {
                                        ".": {},
                                        "f:containerPort": {},
                                        "f:protocol": {},
                                    },
                                },
                                "f:resources": {},
                                "f:terminationMessagePath": {},
                                "f:terminationMessagePolicy": {},
                            }
                        },
                        "f:dnsPolicy": {},
                        "f:enableServiceLinks": {},
                        "f:restartPolicy": {},
                        "f:schedulerName": {},
                        "f:securityContext": {},
                        "f:terminationGracePeriodSeconds": {},
                    }
                },
                "manager": "OpenAPI-Generator",
                "operation": "Update",
                "subresource": None,
            },
            {
                "api_version": "v1",
                "fields_type": "FieldsV1",
                "fields_v1": {
                    "f:status": {
                        "f:conditions": {
                            'k:{"type":"ContainersReady"}': {
                                ".": {},
                                "f:lastProbeTime": {},
                                "f:lastTransitionTime": {},
                                "f:status": {},
                                "f:type": {},
                            },
                            'k:{"type":"Initialized"}': {
                                ".": {},
                                "f:lastProbeTime": {},
                                "f:lastTransitionTime": {},
                                "f:status": {},
                                "f:type": {},
                            },
                            'k:{"type":"Ready"}': {
                                ".": {},
                                "f:lastProbeTime": {},
                                "f:lastTransitionTime": {},
                                "f:status": {},
                                "f:type": {},
                            },
                        },
                        "f:containerStatuses": {},
                        "f:hostIP": {},
                        "f:phase": {},
                        "f:podIP": {},
                        "f:podIPs": {
                            ".": {},
                            'k:{"ip":"10.244.0.42"}': {".": {}, "f:ip": {}},
                        },
                        "f:startTime": {},
                    }
                },
                "manager": "kubelet",
                "operation": "Update",
                "subresource": "status",
            },
        ],
        "name": "integration-test-nginx",
        "namespace": "integration-tests-kresource-creation",
        "owner_references": None,
        "resource_version": "1126730",
        "self_link": None,
        "uid": "a2aa0bcb-5e83-4d33-9def-9e6fdf4e055e",
    },
    "spec": {
        "active_deadline_seconds": None,
        "affinity": None,
        "automount_service_account_token": None,
        "containers": [
            {
                "args": None,
                "command": None,
                "env": None,
                "env_from": None,
                "image": "nginx:1.17.0",
                "image_pull_policy": "IfNotPresent",
                "lifecycle": None,
                "liveness_probe": None,
                "name": "integration-test-nginx",
                "ports": [
                    {
                        "container_port": 80,
                        "host_ip": None,
                        "host_port": None,
                        "name": None,
                        "protocol": "TCP",
                    }
                ],
                "readiness_probe": None,
                "resources": {"limits": None, "requests": None},
                "security_context": None,
                "startup_probe": None,
                "stdin": None,
                "stdin_once": None,
                "termination_message_path": "/dev/termination-log",
                "termination_message_policy": "File",
                "tty": None,
                "volume_devices": None,
                "volume_mounts": [
                    {
                        "mount_path": "/var/run/secrets/kubernetes.io/serviceaccount",
                        "mount_propagation": None,
                        "name": "kube-api-access-h54tt",
                        "read_only": True,
                        "sub_path": None,
                        "sub_path_expr": None,
                    }
                ],
                "working_dir": None,
            }
        ],
        "dns_config": None,
        "dns_policy": "ClusterFirst",
        "enable_service_links": True,
        "ephemeral_containers": None,
        "host_aliases": None,
        "host_ipc": None,
        "host_network": None,
        "host_pid": None,
        "host_users": None,
        "hostname": None,
        "image_pull_secrets": None,
        "init_containers": None,
        "node_name": "aks-default-58967249-vmss000000",
        "node_selector": None,
        "os": None,
        "overhead": None,
        "preemption_policy": "PreemptLowerPriority",
        "priority": 0,
        "priority_class_name": None,
        "readiness_gates": None,
        "restart_policy": "Always",
        "runtime_class_name": None,
        "scheduler_name": "default-scheduler",
        "security_context": {
            "fs_group": None,
            "fs_group_change_policy": None,
            "run_as_group": None,
            "run_as_non_root": None,
            "run_as_user": None,
            "se_linux_options": None,
            "seccomp_profile": None,
            "supplemental_groups": None,
            "sysctls": None,
            "windows_options": None,
        },
        "service_account": "default",
        "service_account_name": "default",
        "set_hostname_as_fqdn": None,
        "share_process_namespace": None,
        "subdomain": None,
        "termination_grace_period_seconds": 30,
        "tolerations": [
            {
                "effect": "NoExecute",
                "key": "node.kubernetes.io/not-ready",
                "operator": "Exists",
                "toleration_seconds": 300,
                "value": None,
            },
            {
                "effect": "NoExecute",
                "key": "node.kubernetes.io/unreachable",
                "operator": "Exists",
                "toleration_seconds": 300,
                "value": None,
            },
        ],
        "topology_spread_constraints": None,
        "volumes": [
            {
                "aws_elastic_block_store": None,
                "azure_disk": None,
                "azure_file": None,
                "cephfs": None,
                "cinder": None,
                "config_map": None,
                "csi": None,
                "downward_api": None,
                "empty_dir": None,
                "ephemeral": None,
                "fc": None,
                "flex_volume": None,
                "flocker": None,
                "gce_persistent_disk": None,
                "git_repo": None,
                "glusterfs": None,
                "host_path": None,
                "iscsi": None,
                "name": "kube-api-access-h54tt",
                "nfs": None,
                "persistent_volume_claim": None,
                "photon_persistent_disk": None,
                "portworx_volume": None,
                "projected": {
                    "default_mode": 420,
                    "sources": [
                        {
                            "config_map": None,
                            "downward_api": None,
                            "secret": None,
                            "service_account_token": {
                                "audience": None,
                                "expiration_seconds": 3607,
                                "path": "token",
                            },
                        },
                        {
                            "config_map": {
                                "items": [
                                    {"key": "ca.crt", "mode": None, "path": "ca.crt"}
                                ],
                                "name": "kube-root-ca.crt",
                                "optional": None,
                            },
                            "downward_api": None,
                            "secret": None,
                            "service_account_token": None,
                        },
                        {
                            "config_map": None,
                            "downward_api": {
                                "items": [
                                    {
                                        "field_ref": {
                                            "api_version": "v1",
                                            "field_path": "metadata.namespace",
                                        },
                                        "mode": None,
                                        "path": "namespace",
                                        "resource_field_ref": None,
                                    }
                                ]
                            },
                            "secret": None,
                            "service_account_token": None,
                        },
                    ],
                },
                "quobyte": None,
                "rbd": None,
                "scale_io": None,
                "secret": None,
                "storageos": None,
                "vsphere_volume": None,
            }
        ],
    },
    "status": {
        "conditions": [
            {
                "last_probe_time": None,
                "last_transition_time": datetime.datetime(
                ),
                "message": None,
                "reason": None,
                "status": "True",
                "type": "Initialized",
            },
            {
                "last_probe_time": None,
                "last_transition_time": datetime.datetime(
                ),
                "message": None,
                "reason": None,
                "status": "True",
                "type": "Ready",
            },
            {
                "last_probe_time": None,
                "last_transition_time": datetime.datetime(
                ),
                "message": None,
                "reason": None,
                "status": "True",
                "type": "ContainersReady",
            },
            {
                "last_probe_time": None,
                "last_transition_time": datetime.datetime(
                ),
                "message": None,
                "reason": None,
                "status": "True",
                "type": "PodScheduled",
            },
        ],
        "container_statuses": [
            {
                "container_id": "containerd://a0afd2c91b3b7c5670676910b21d69248ed4430f49726c93669e6ac2f036164c",
                "image": "docker.io/library/nginx:1.17.0",
                "image_id": "docker.io/library/nginx@sha256:bdbf36b7f1f77ffe7bd2a32e59235dff6ecf131e3b6b5b96061c652f30685f3a",
                "last_state": {"running": None, "terminated": None, "waiting": None},
                "name": "integration-test-nginx",
                "ready": True,
                "restart_count": 0,
                "started": True,
                "state": {
                    "running": {
                    },
                    "terminated": None,
                    "waiting": None,
                },
            }
        ],
        "ephemeral_container_statuses": None,
        "host_ip": "10.224.0.4",
        "init_container_statuses": None,
        "message": None,
        "nominated_node_name": None,
        "phase": "Running",
        "pod_i_ps": [{"ip": "10.244.0.42"}],
        "pod_ip": "10.244.0.42",
        "qos_class": "BestEffort",
        "reason": None,
    },
}

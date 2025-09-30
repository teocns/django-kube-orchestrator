## Alleo Cobrowsing API

Production-oriented Django REST API for provisioning and managing ephemeral, per-route "cobrowsing" application containers on Kubernetes.

Each user space is represented by a `Container` (a Kubernetes Pod plus TCP/UDP Services and an NGINX Ingress path). The API creates, starts, stops, and deletes these containers transactionally, wiring WebRTC (via NEKO) through STUN/TURN and exposing a stable `app_url` like `http://<nginx-ip>/<route>/`.


### What this does
- Creates a namespaced Pod for a session with configurable CPU/memory.
- Exposes HTTP and per-user UDP ports via Services and a UDPRoute.
- Adds/removes paths in a shared NGINX Ingress for HTTP access.
- Persists Chromium preferences via a PVC subPath per session.
- Orchestrates all K8s resource mutations atomically to avoid drift.
- Returns live Pod status and the URL clients should use to connect.


### Core focuses
- **Reliability**: K8s operations run inside an atomic context to avoid partial state (see `backend.atomic`).
- **Observability**: Every K8s resource persists a version/body for inspection (see `backend.models.kubernetes_resource`).
- **Performance**: Minimal Django surface, DRF viewsets, JSON-only renderers, and optional wait-for-running semantics.
- **Security hygiene**: Admin user is created via migration from environment variables; reserved routes and password plumbing are validated.


## Architecture at a glance
- `backend/models/container/Container` — domain model for a user session. It validates routes and toggles `stopped` state.
- `backend/interactors/container.py` — high-level orchestration to create/start/stop/delete containers and mutate Ingress/Services/UDPRoute.
- `backend/resources_factory/*` — factories for K8s resource bodies (Pod, Services, UDPRoute, Jobs).
- `lib/k8s/*` — thin Kubernetes client wrappers, resource kinds, operations, and locking.
- `backend/atomic/*` — ensures multi-resource K8s operations are executed atomically.
- `backend/views/*` and `api/urls.py` — DRF viewsets exposing `containers` and `resources` endpoints.

Routers (see `api/urls.py`):
- `GET/POST /containers/` — list and create sessions
- `GET /containers/{route}/` — detail by `route`
- `POST /containers/{route}/start` — start session
- `POST /containers/{route}/stop` — stop session
- `GET /containers/{route}/status` — current Pod status
- `GET /resources/` — list tracked K8s resources
- `GET /resources/{id}/` — detail with live `version` body


### Visual architecture

Sequence (create container):

```mermaid
sequenceDiagram
    autonumber
    actor Client
    participant API as Django API (DRF)
    participant Interactor as Container Interactor
    participant Atomic as K8S Atomic Context
    participant K8s as Kubernetes API Server
    participant Ingress as NGINX Ingress
    participant Redis as Redis (ICE)
    participant Pod as Pod (NEKO)
    participant Svc as Services (TCP/UDP)
    participant UDPRoute as UDPRoute
    participant PVC as PersistentVolumeClaim

    Client->>API: POST /containers { route, cpu, memory, wait_for_running }
    API->>Interactor: create_container(...)
    Interactor->>Atomic: begin()
    Atomic->>K8s: create Service (TCP :8080)
    Atomic->>K8s: create Service (UDP :62001..)
    Atomic->>K8s: create UDPRoute
    Atomic->>Ingress: add path /{route} -> svc:8080
    Note over Interactor,K8s: ensure old Pod is terminated (if exists)
    Interactor->>K8s: create Pod (NEKO) with resources/tags
    K8s-->>PVC: mount subPath per session
    Pod->>Redis: read ice_servers_ip_address
    Pod-->>Client: WebRTC via STUN/TURN
    K8s-->>API: Pod status Running
    API-->>Client: 201 { app_url, stopped:false }
```

Component topology:

```mermaid
graph TD
    subgraph Client Side
        U[Browser]
    end

    subgraph Cluster_Namespace
        %% namespace: APP_CONTAINERS_NAMESPACE
        NGINX[NGINX Ingress]
        SVC_TCP[TCP Service 8080]
        SVC_UDP[UDP Service 62001+]
        UR[UDPRoute]
        POD[Pod - NEKO]
        PVC[(PVC: chromium prefs subPath)]
    end

    subgraph Control Plane
        API[DRF + Django]
        INT[Container Interactor]
        AT[Atomic Ops Context]
        LIB[lib.k8s wrappers]
        KAPIS[Kubernetes API Server]
        DB[(MySQL)]
        REDIS[(Redis)]
    end

    U -->|HTTP| NGINX
    NGINX --> SVC_TCP --> POD
    U -->|UDP| UR --> SVC_UDP --> POD
    POD -. mounts .-> PVC

    API --> INT --> AT --> LIB --> KAPIS
    API <--> DB
    API <--> REDIS

    AT -. ensures atomicity .- KAPIS
    NGINX -. path /{route} .- API
```


## Requirements
- Python 3.10+
- Kubernetes cluster and kubeconfig (`~/.kube/config`) with permissions to create Pods/Services/Ingress/UDPRoute in the target namespace
- MySQL (for Django DB)
- Redis (used by `lib.cache` and for ICE server discovery)

Key Python dependencies (see `requirements.txt`): Django, Django REST Framework, mysqlclient, kubernetes, redis, vcrpy, pytest, picklefield, jsonpatch.


## Configuration
Minimal envs (see `api/settings.py` for full list):
- DB: `MYSQL_DB`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_HOST`, `MYSQL_PORT`
- K8s: `APP_CONTAINERS_NAMESPACE`, `APP_IMAGE_SHA`
- Auth (migration): `ADMIN_USER_NAME`, `ADMIN_USER_PASSWORD`


## Quickstart (local)
```
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```
Prereqs: set env vars; kube context can create resources in `APP_CONTAINERS_NAMESPACE` and has an Ingress `containers-ingress`.


## Docker
```
docker build -t alleo-cobrowsing-api .
docker run --rm -p 8000:8000 \
  --env-file .env \
  -v $HOME/.kube/config:/root/.kube/config:ro \
  alleo-cobrowsing-api
```


## API
See routers above. Auth via DRF session or basic auth.


## Testing
```
pytest -q
```

Notes:
- Integration tests use `vcrpy`. When you change clusters or low-level K8s behavior, delete `tests/integration/vcr_cassettes/*` so fixtures are refreshed.
- Tests expect access to a live or replayable Kubernetes context and may rely on Redis.


 






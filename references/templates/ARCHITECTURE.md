# Architecture

> Last updated: YYYY-MM-DD

## Overview
<!-- 3–5 lines: architectural style (monolith, layered, hexagonal, microservices, serverless…) and the main components. -->

```mermaid
flowchart LR
    Client[Client] --> API[API]
    API --> DB[(Database)]
```

## Components
| Component | Responsibility | Location |
|---|---|---|
| | | `src/...` |

## Main flows
<!-- One subsection per critical flow (auth, checkout, ingestion…). -->

### Flow: <name>
```mermaid
sequenceDiagram
    participant U as User
    participant A as API
    participant D as DB
    U->>A: request
    A->>D: query
    D-->>A: result
    A-->>U: response
```
1. Step-by-step, with file references (`src/routes/x.ts:12`).

## Data model
<!-- Main entities and relations. Mermaid erDiagram if it helps. -->

## External integrations
| Service | Purpose | Config (env var names) |
|---|---|---|
| | | |

## Conventions
<!-- Naming, folder rules, error handling, layering rules a contributor must follow. -->
-

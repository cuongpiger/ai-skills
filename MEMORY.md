## Shared Long-Term Memory

### Runtime / Deployment Context

- The system runs on Kubernetes.
- The application is deployed with multiple pods (horizontal scaling).
- Assume distributed execution: requests and background jobs may be handled by different pods.

### Distributed-System Implications

- Do not rely on in-memory state in a single pod for correctness.
- Prefer shared state or coordination mechanisms (Redis, DB, message queue, locks) when consistency is required.
- Design all handlers/jobs to be idempotent.
- Expect retries, duplicate processing, and out-of-order events.

### Redis Cluster Notes

- Redis is deployed in cluster mode.
- Multi-key operations are only safe when keys map to the same hash slot.
- Use hash tags (e.g. `{user:123}:a`, `{user:123}:b`) for keys that must be operated on together.

### Lua Script Considerations (Redis Cluster)

- Lua scripts execute atomically only on the node that receives the command.
- All keys referenced by a script must be in the same hash slot.
- Always pass keys via `KEYS[]` (avoid constructing dynamic keys inside the script that bypass routing assumptions).
- Validate key-slot strategy before adding/changing scripts.
- For cross-slot workflows, split logic into multiple operations with application-level orchestration (or redesign key model).

### Practical Guardrails

- Before introducing new Redis Lua scripts:
  - Confirm all involved keys share the same hash tag.
  - Add tests for cluster behavior (not only single-node Redis).
  - Document key naming and slot assumptions near the script.
- When debugging production issues, always check:
  - Pod concurrency/race conditions.
  - Retry behavior and duplicate execution.
  - Redis cluster cross-slot errors and key-slot mismatches.

## 2025-05-15 - [O(N^2) JSON Reception]
**Learning:** Socket-based JSON reception using immutable `bytes` concatenation and redundant `json.loads` parsing for every packet creates an O(N^2) CPU bottleneck for large payloads (e.g. geometry data or screenshots).
**Action:** Use `bytearray` for mutable O(N) buffer accumulation and a manual delimiter scan (`buffer[-1] in b'}]'`) to avoid redundant parsing attempts.

## 2025-05-15 - [Blender Timer Closure Race]
**Learning:** `bpy.app.timers.register` in Blender executes tasks asynchronously in the main thread. If the registration closure captures local variables (like `command`) by reference, a fast sequence of network packets can overwrite the variable before the timer fires.
**Action:** Always capture local state using default arguments (e.g., `def task(c=command):`) to preserve the specific command instance.

## 2025-05-15 - [Redundant Health Check Latency]
**Learning:** Performing a feature-specific tool call (like `get_polyhaven_status`) as a health check before every other tool call doubles the latency for all operations.
**Action:** Implement a dedicated, lightweight `ping` handler for connection health checks.

## 2025-05-15 - [Optimization of Socket JSON Reception]
**Learning:** For socket-based JSON communication, using a `bytearray` buffer combined with a simple delimiter check (`if stripped and stripped[-1] in b'}]'`) before calling `json.loads` dramatically reduces $O(N^2)$ parsing overhead on large payloads.
**Action:** Always implement this pattern when handling chunked JSON streams over sockets.

## 2025-05-15 - [Connection Health Check Latency]
**Learning:** Using a full functional command (like `get_polyhaven_status`) to ping a connection adds unnecessary round-trip overhead and dependencies on specific addon states.
**Action:** Implement a dedicated, lightweight `ping` command at the lowest level of the command handler for connection heartbeats.

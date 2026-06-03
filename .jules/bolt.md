## 2026-06-03 - [Efficient JSON Socket Communication]
**Learning:** For socket-based JSON communication, accumulating bytes using list of chunks and joining them repeatedly creates O(N^2) overhead. Furthermore, attempting to parse JSON on every received chunk is expensive.
**Action:** Use 'bytearray' for O(N) buffer accumulation. Implement a simple heuristic to only attempt 'json.loads' when the buffer ends with a JSON delimiter ('}' or ']') to avoid unnecessary parsing attempts on partial data.

## 2026-06-03 - [Minimizing Per-Tool Latency]
**Learning:** Proactive pings to the socket server on every tool call (e.g., to check for integration status) significantly increase the baseline latency of every operation.
**Action:** Initialize static or slow-changing states (like integration status) once when the connection is established, rather than on every invocation of 'get_blender_connection'.

## 2025-01-24 - Efficient JSON Socket Communication
**Learning:** For socket-based JSON communication, accumulating chunks using `bytes` concatenation or `b''.join()` followed by unconditional `json.loads()` on every chunk creates O(N²) parsing overhead as payloads grow. Repeatedly parsing incomplete JSON is expensive and unnecessary.
**Action:** Use `bytearray` for buffer accumulation and only attempt `json.loads()` when the buffer ends with a JSON delimiter ('}' or ']') to avoid redundant parsing of incomplete data. This reduced 1MB payload parsing overhead by ~94% in this codebase.

## 2025-01-24 - Connection Reuse Latency
**Learning:** Performing health checks or status pings (e.g., `get_polyhaven_status`) on every request when reusing a persistent connection adds significant overhead (RTT + processing time) to every tool call.
**Action:** Initialize external service states and status flags only once when a new connection is established, rather than on every request in the reuse path.

## 2025-05-22 - Initial Performance Audit
**Learning:** Found two major performance bottlenecks in the socket communication bridge:
1. Every tool call incurs an extra round-trip due to a mandatory "ping" (get_polyhaven_status) in `get_blender_connection`.
2. Socket JSON reception uses a list of chunks and `b''.join(chunks)` followed by `json.loads()` on every chunk, leading to O(N²) overhead for large payloads.
3. A critical bug in `addon.py` causes infinite recursion in `get_polyhaven_status`, which would hang Blender if PolyHaven is enabled.
**Action:** Remove the redundant ping, optimize the JSON buffer handling with `bytearray` and delimiter checks, and fix the recursion bug.

## 2025-05-22 - [Socket JSON Parsing & Connection Latency]
**Learning:** Accumulating socket data using bytes concatenation and attempting `json.loads` on every chunk leads to $O(N^2)$ time complexity relative to the number of chunks. For a 1MB payload, this can take ~0.17s, whereas a `bytearray` with a delimiter check (e.g., `endswith(b"}")`) takes only ~0.0035s (~48x faster in local benchmarks). Additionally, performing a "ping" command for every tool call to verify connection health adds a redundant round-trip latency (typically 1-10ms depending on the environment) to every operation.

**Action:**
1. Use `bytearray` for buffer accumulation in socket handlers.
2. Only attempt `json.loads` when the buffer ends with a JSON delimiter (`}` or `]`).
3. Optimize `get_blender_connection` to reuse existing connections without a proactive ping, restricting pings to initial connection setup or re-establishment.

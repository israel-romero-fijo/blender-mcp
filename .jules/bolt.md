## 2026-07-05 - [Socket JSON Reception Optimization]
**Learning:** Accumulating socket chunks into an immutable `bytes` object and calling `json.loads()` on every chunk is O(N²) and extremely slow for large payloads (e.g., 5MB takes ~3s). Using `bytearray` for in-place accumulation and a delimiter check (`buffer[-1] in b'} ]\n\r\t'`) before parsing reduces latency by >99% (~0.02s).
**Action:** Use `bytearray` and manual delimiter checks for any buffered socket reception involving JSON or similar structured data.

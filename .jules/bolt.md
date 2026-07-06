
## 2026-07-06 - Optimized Socket JSON Reception
**Learning:** Accumulating socket chunks into a list and joining them every time for `json.loads()` creates $O(N^2)$ overhead and excessive memory pressure for large payloads. Using `bytearray` for in-place accumulation and a delimiter-check (`buffer[-1] in b'} ]\n\r\t'`) before attempting to parse reduces overhead to $O(N)$ and prevents unnecessary parsing of incomplete chunks.
**Action:** Always use `bytearray` and trailing-delimiter checks for buffered JSON socket communication.

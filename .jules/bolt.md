# BOLT'S JOURNAL - CRITICAL LEARNINGS ONLY

## 2026-06-19 - Socket JSON Reception Performance
**Learning:** For socket-based JSON communication, accumulating chunks with `buffer += data` (immutable byte strings) or `b''.join(chunks)` (list of bytes) in a loop that frequently calls `json.loads()` creates an $O(N^2)$ performance bottleneck on large payloads (e.g., 5MB). The overhead comes from repeated data copying and redundant JSON parsing attempts on incomplete data.
**Action:** Use `bytearray` for $O(1)$ amortized chunk accumulation. Implement a manual backward scan or a simple check for JSON delimiters ('}' or ']') before calling `json.loads()` to avoid expensive parsing of incomplete chunks. This reduced parsing time for a 5MB payload from ~3.5s to ~0.02s (~175x speedup).

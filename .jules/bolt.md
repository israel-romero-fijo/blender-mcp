# Bolt's Journal - Performance Learnings

## 2025-05-15 - [O(N^2) JSON Reception]
**Learning:** In socket-based JSON communication, repeatedly calling `json.loads(b''.join(chunks))` inside a reception loop causes $O(N^2)$ overhead because the buffer is re-allocated and re-scanned on every chunk. Using a `bytearray` for in-place accumulation and performing a manual delimiter check (e.g., `buffer[-1] in b'} ]\n\r\t'`) before attempting to parse reduces overhead by over 99% for large payloads.
**Action:** Always use `bytearray` and delimiter-gated parsing for streamed JSON socket reception.

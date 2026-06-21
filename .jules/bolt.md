## 2025-05-15 - Socket JSON Reception Performance
**Learning:** Re-parsing growing JSON buffers from socket streams in an O(N^2) loop causes extreme latency for large payloads (e.g., scene info with many objects). Checking for common JSON delimiters (`} ] \n \r \t`) before attempting `json.loads()` on a `bytearray` buffer dramatically reduces unnecessary parsing attempts.
**Action:** Always use `bytearray` for buffer accumulation and perform a fast delimiter check before calling `json.loads()` in long-running socket reception loops.

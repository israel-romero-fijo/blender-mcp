# Bolt's Journal - Critical Learnings Only

## 2025-05-15 - Optimized Socket JSON Reception
**Learning:** Repetitive `b''.join(chunks)` and `json.loads()` on every chunk in a socket loop is O(N²) and extremely CPU intensive for large payloads. Using `bytearray` for in-place buffer expansion and a trailing-delimiter check significantly reduces parsing attempts and memory overhead.
**Action:** Always use `bytearray` with a delimiter check (`buffer[-1] in b'} ] \n \r \t'`) when receiving JSON over sockets.

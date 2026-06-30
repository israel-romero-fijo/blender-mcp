## 2025-05-15 - Optimized Socket JSON Reception
**Learning:** O(N²) overhead from repeated `b''.join(chunks)` and unnecessary `json.loads()` calls on every TCP packet significantly impacts socket communication performance for large payloads (e.g., screenshots, 3D model metadata).
**Action:** Use `bytearray` for buffer accumulation and implement a manual backward delimiter check (e.g., `if buffer and buffer[-1] in b'} ]\n\r\t'`) to avoid premature and expensive JSON parsing attempts.

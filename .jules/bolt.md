## 2025-05-22 - Optimized Socket JSON Reception
**Learning:** Accumulating socket chunks into a list and `b''.join(chunks).decode('utf-8')` on every chunk is $O(N^2)$ and causes excessive string decoding overhead. `json.loads()` in Python 3.6+ can handle `bytearray` directly, avoiding the decode step. A lightweight delimiter check (`buffer[-1] in b'} ]\n\r\t'`) before calling `json.loads()` avoids unnecessary parsing attempts.
**Action:** Use `bytearray` for buffer accumulation and perform a trailing delimiter check before attempting to parse JSON from socket streams.

## 2025-05-14 - Optimized Socket JSON Reception
**Learning:** For socket-based JSON communication, repeated concatenation of bytes and attempts to parse incomplete JSON lead to O(N²) time complexity. Using `bytearray` for buffer accumulation and a quick delimiter check (`buffer.rstrip()[-1:] in b'}]'`) significantly reduces overhead.
**Action:** Always use buffered reception with `bytearray` and guard `json.loads` calls with a trailing delimiter check when handling streaming JSON.

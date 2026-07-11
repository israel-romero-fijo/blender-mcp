## 2025-05-15 - Socket Reception Optimization
**Learning:** For socket-based JSON communication, using `bytearray` for buffer accumulation and performing a manual backward check for delimiters (e.g., `buffer[-1] in b'} ]\n\r\t'`) before calling `json.loads()` significantly reduces overhead. `json.loads()` can also handle `bytearray` directly, avoiding redundant `.decode('utf-8')` calls.
**Action:** Always use `bytearray` and delimiter-check patterns for socket reception of JSON payloads, especially for large transfers.

## 2026-06-26 - Efficient Socket JSON Reception
**Learning:** For socket-based JSON communication, using `bytearray` instead of repeated `bytes` concatenation avoids $O(N^2)$ overhead. Additionally, performing a manual check for delimiters (e.g., `buffer[-1] in b'} ] \n \r \t'`) before calling `json.loads()` avoids the high cost of repeated parsing attempts and exception handling for large, incomplete payloads.
**Action:** Always use `bytearray` for buffer accumulation and implement trailing delimiter heuristics when receiving JSON over sockets.

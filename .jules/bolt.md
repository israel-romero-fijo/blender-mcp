## 2026-06-15 - Optimize JSON Reception Performance
**Learning:** In socket-based JSON communication, repeatedly calling `json.loads()` on an accumulating buffer as new chunks arrive leads to O(N²) parsing overhead. A simple heuristic check for trailing delimiters (`}` or `]`) can skip redundant parsing attempts.
**Action:** Use `bytearray` for buffer accumulation and check `buffer.rstrip()[-1] in b'}]'` before attempting to parse.

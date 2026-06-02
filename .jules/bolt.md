## 2025-05-15 - [O(N²) JSON Parsing Bottleneck in Socket Stream]
**Learning:** In socket-based communication where JSON is received in chunks, the pattern of joining all chunks and attempting `json.loads()` on every new chunk creates O(N²) complexity. For large payloads like screenshots or 3D models, this becomes a major bottleneck. A simple heuristic check (e.g., verifying the last byte is a JSON delimiter like `}` or `]`) can skip ~99% of expensive parsing attempts.

**Action:** Always use `bytearray` for buffer accumulation in Python socket servers and gate JSON parsing attempts behind a delimiter check when handling streamed JSON payloads.

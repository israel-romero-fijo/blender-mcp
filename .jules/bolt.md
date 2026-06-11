# Bolt's Journal - BlenderMCP Performance Learnings

## 2025-05-22 - JSON Reception Optimization
**Learning:** `json.loads` overhead in a loop with `b''.join(chunks)` is O(N^2) where N is the number of chunks, due to repetitive parsing and string concatenation. Using a `bytearray` and checking for JSON delimiters (`}` or `]`) before attempting to parse significantly reduces the number of `json.loads` calls and avoids frequent re-allocations.
**Action:** Implement `bytearray` buffer and trailing delimiter check for socket JSON reception.

# Bolt's Performance Journal ⚡

## 2025-05-14 - O(N²) JSON Reception Bottleneck
**Learning:** Accumulating socket chunks using list-based `b''.join(chunks)` or string/bytes concatenation `buffer += data` leads to O(N²) time complexity. For large payloads (e.g., 5MB), this can take several seconds. Additionally, calling `json.loads()` on every chunk is extremely expensive.
**Action:** Use `bytearray` for efficient buffer accumulation with `.extend()`. Implement a fast delimiter check (`if buffer and buffer[-1] in b'} ] \n \r \t':`) to only attempt JSON parsing when the buffer likely contains a complete message.

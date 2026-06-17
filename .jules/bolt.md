# Bolt's Performance Journal

## 2025-05-22 - Socket JSON Reception Bottleneck
**Learning:** Accumulating socket chunks in a list and calling `b''.join(chunks).decode('utf-8')` on every iteration is $O(N^2)$ due to repeated copying and string conversions. Additionally, calling `json.loads()` on every chunk for large payloads is extremely expensive. A simple `buffer.rstrip()` call in the receiving loop also introduces $O(N^2)$ overhead because it creates a new copy of the buffer on every chunk.
**Action:** Use `bytearray` for $O(1)$ amortized accumulation. Use a manual backward scan for non-whitespace to check for delimiters ('}' or ']') to avoid $O(N)$ copies and unnecessary parsing attempts. This combined approach yielded a ~240x speedup for 5MB payloads.

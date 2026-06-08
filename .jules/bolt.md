## 2026-06-08 - [Initial Entry]
**Learning:** Performance-obsessed agent "Bolt" initialized. Identified inefficiencies in socket communication (round-trip pings on every tool call and O(N^2) JSON buffering/parsing).
**Action:** Will implement `bytearray` buffering and delimiter-check for JSON reception, and remove redundant connection pings.

## 2026-06-08 - [Socket Optimization Impact]
**Learning:** Removing redundant "ping" commands in `get_blender_connection` reduces latency by 100% of the ping time per tool call. Transitioning to `bytearray` and delimiter-checked parsing avoids O(N^2) overhead and unnecessary CPU cycles for JSON parsing on partial data.
**Action:** Applied these patterns to both `server.py` and `addon.py` for symmetrical optimization.

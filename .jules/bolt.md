## 2025-05-14 - Optimized Socket JSON Reception
**Learning:** For socket-based JSON communication, using `bytearray` for buffer accumulation and a manual backward delimiter check (e.g., `buffer[-1] in b'} ]\n\r\t'`) before calling `json.loads()` drastically reduces parsing overhead. `json.loads()` can process `bytearray` directly.
**Action:** Always implement buffered reception with delimiter heuristics for high-frequency or large-payload socket communication.

## 2025-05-14 - Blender Addon Thread Safety
**Learning:** When scheduling commands in Blender's main thread via `bpy.app.timers.register` from a background socket thread, use a default argument in the closure (e.g., `def execute_wrapper(cmd=command):`) to capture the current value by value.
**Action:** Avoid capturing loop variables by reference in asynchronous timers to prevent race conditions.

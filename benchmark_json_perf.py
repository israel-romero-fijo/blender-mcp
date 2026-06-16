
import json
import time
import io

def receive_inefficient(chunks):
    start_time = time.time()
    received_chunks = []
    for chunk in chunks:
        received_chunks.append(chunk)
        try:
            data = b''.join(received_chunks)
            # Simulate the decode and json.loads
            json.loads(data.decode('utf-8'))
            return time.time() - start_time, len(data)
        except json.JSONDecodeError:
            continue
    return time.time() - start_time, 0

def receive_efficient(chunks):
    start_time = time.time()
    buffer = bytearray()
    for chunk in chunks:
        buffer.extend(chunk)
        # Optimization: Only try to parse if it looks like a complete JSON
        stripped = buffer.rstrip()
        if stripped and stripped[-1] in b'}]':
            try:
                json.loads(buffer.decode('utf-8'))
                return time.time() - start_time, len(buffer)
            except json.JSONDecodeError:
                continue
    return time.time() - start_time, 0

# Create a large JSON object
large_data = {"data": "x" * (1024 * 1024)} # 1MB of data
json_data = json.dumps(large_data).encode('utf-8')

# Split into 8KB chunks
chunk_size = 8192
chunks = [json_data[i:i + chunk_size] for i in range(0, len(json_data), chunk_size)]

print(f"Number of chunks: {len(chunks)}")
print("Running inefficient benchmark...")
t_inf, size_inf = receive_inefficient(chunks)
print(f"Inefficient: {t_inf:.4f}s (size: {size_inf} bytes)")

print("Running efficient benchmark...")
t_eff, size_eff = receive_efficient(chunks)
print(f"Efficient: {t_eff:.4f}s (size: {size_eff} bytes)")

print(f"Speedup: {t_inf / t_eff:.1f}x")

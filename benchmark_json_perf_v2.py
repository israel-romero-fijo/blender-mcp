
import json
import time

def receive_inefficient(chunks):
    start_time = time.time()
    received_chunks = []
    for chunk in chunks:
        received_chunks.append(chunk)
        try:
            data = b''.join(received_chunks)
            json.loads(data.decode('utf-8'))
            return time.time() - start_time, len(data)
        except json.JSONDecodeError:
            continue
    return time.time() - start_time, 0

def receive_efficient_list(chunks):
    start_time = time.time()
    received_chunks = []
    for chunk in chunks:
        received_chunks.append(chunk)
        # Optimization: Only try to parse if it looks like a complete JSON
        if chunk.rstrip().endswith(b'}') or chunk.rstrip().endswith(b']'):
            try:
                data = b''.join(received_chunks)
                json.loads(data.decode('utf-8'))
                return time.time() - start_time, len(data)
            except json.JSONDecodeError:
                continue
    return time.time() - start_time, 0

def receive_efficient_bytearray(chunks):
    start_time = time.time()
    buffer = bytearray()
    for chunk in chunks:
        buffer.extend(chunk)
        # Optimization: Only try to parse if it looks like a complete JSON
        stripped = buffer.rstrip()
        if stripped and (stripped[-1] == ord('}') or stripped[-1] == ord(']')):
            try:
                json.loads(buffer.decode('utf-8'))
                return time.time() - start_time, len(buffer)
            except json.JSONDecodeError:
                continue
    return time.time() - start_time, 0

# Create a large JSON object
large_data = {"data": "x" * (5 * 1024 * 1024)} # 5MB of data
json_data = json.dumps(large_data).encode('utf-8')

# Split into 8KB chunks
chunk_size = 8192
chunks = [json_data[i:i + chunk_size] for i in range(0, len(json_data), chunk_size)]

print(f"Number of chunks: {len(chunks)}")

print("Running inefficient benchmark...")
t_inf, _ = receive_inefficient(chunks)
print(f"Inefficient: {t_inf:.4f}s")

print("Running efficient (list + join) benchmark...")
t_eff_list, _ = receive_efficient_list(chunks)
print(f"Efficient (list): {t_eff_list:.4f}s")

print("Running efficient (bytearray) benchmark...")
t_eff_ba, _ = receive_efficient_bytearray(chunks)
print(f"Efficient (bytearray): {t_eff_ba:.4f}s")

print(f"Speedup vs Inefficient: {t_inf / t_eff_ba:.1f}x")
print(f"Speedup of bytearray vs list: {t_eff_list / t_eff_ba:.1f}x")

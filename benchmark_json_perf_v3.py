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

def receive_efficient_v3(chunks):
    start_time = time.time()
    buffer = bytearray()
    for chunk in chunks:
        buffer.extend(chunk)
        s = chunk.rstrip()
        if s and s[-1] in b'}]':
            try:
                # json.loads supports bytes/bytearray since 3.6+
                json.loads(buffer)
                return time.time() - start_time, len(buffer)
            except json.JSONDecodeError:
                continue
    return time.time() - start_time, 0

# 5MB of data
large_data = {"data": "x" * (5 * 1024 * 1024)}
json_data = json.dumps(large_data).encode('utf-8')
chunk_size = 8192
chunks = [json_data[i:i + chunk_size] for i in range(0, len(json_data), chunk_size)]

print(f"Number of chunks: {len(chunks)}")
print("Running inefficient benchmark...")
t_inf, _ = receive_inefficient(chunks)
print(f"Inefficient: {t_inf:.4f}s")

print("Running efficient v3 benchmark...")
t_eff, _ = receive_efficient_v3(chunks)
print(f"Efficient v3: {t_eff:.4f}s")

print(f"Speedup: {t_inf / t_eff:.1f}x")

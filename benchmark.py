import json
import time
import io

def simulate_receive_old_addon(data_bytes, chunk_size=8192):
    buffer = b''
    start_time = time.time()
    call_count = 0
    for i in range(0, len(data_bytes), chunk_size):
        chunk = data_bytes[i:i+chunk_size]
        buffer += chunk
        call_count += 1
        try:
            json.loads(buffer.decode('utf-8'))
            # Success
            break
        except json.JSONDecodeError:
            pass
    end_time = time.time()
    return end_time - start_time, call_count

def simulate_receive_old_server(data_bytes, chunk_size=8192):
    chunks = []
    start_time = time.time()
    call_count = 0
    for i in range(0, len(data_bytes), chunk_size):
        chunk = data_bytes[i:i+chunk_size]
        chunks.append(chunk)
        call_count += 1
        try:
            data = b''.join(chunks)
            json.loads(data.decode('utf-8'))
            # Success
            break
        except json.JSONDecodeError:
            continue
    end_time = time.time()
    return end_time - start_time, call_count

def simulate_receive_new(data_bytes, chunk_size=8192):
    buffer = bytearray()
    start_time = time.time()
    call_count = 0
    for i in range(0, len(data_bytes), chunk_size):
        chunk = data_bytes[i:i+chunk_size]
        buffer.extend(chunk)
        call_count += 1

        # Performance Optimization: Only try to parse if it looks like a complete JSON
        if buffer and buffer.rstrip()[-1:] in b'}]':
            try:
                json.loads(buffer)
                # Success
                break
            except json.JSONDecodeError:
                pass
    end_time = time.time()
    return end_time - start_time, call_count

if __name__ == "__main__":
    # Create a large JSON payload (approx 1MB)
    payload = {"data": "x" * (1024 * 1024)}
    payload_json = json.dumps(payload)
    payload_bytes = payload_json.encode('utf-8')

    print(f"Payload size: {len(payload_bytes) / 1024 / 1024:.2f} MB")

    t_addon, c_addon = simulate_receive_old_addon(payload_bytes)
    print(f"Old Addon logic: {t_addon:.4f}s, {c_addon} calls to json.loads")

    t_server, c_server = simulate_receive_old_server(payload_bytes)
    print(f"Old Server logic: {t_server:.4f}s, {c_server} calls to json.loads")

    t_new, c_new = simulate_receive_new(payload_bytes)
    print(f"New Optimized logic: {t_new:.4f}s, {c_new} calls to json.loads")

    print(f"Improvement over addon: {t_addon / t_new:.2f}x")
    print(f"Improvement over server: {t_server / t_new:.2f}x")

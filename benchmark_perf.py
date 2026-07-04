import socket
import json
import time
import threading

def start_mock_blender(port, payload_size):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(('localhost', port))
    server.listen(1)

    def handle_client():
        conn, addr = server.accept()
        try:
            # Receive command
            conn.recv(1024)

            # Send large response
            large_data = {"status": "success", "result": "a" * payload_size}
            response = json.dumps(large_data).encode('utf-8')
            conn.sendall(response)
        finally:
            conn.close()
            server.close()

    threading.Thread(target=handle_client).start()

def receive_full_response_old(sock, buffer_size=8192):
    chunks = []
    sock.settimeout(10.0)
    try:
        while True:
            chunk = sock.recv(buffer_size)
            if not chunk:
                break
            chunks.append(chunk)
            try:
                data = b''.join(chunks)
                json.loads(data.decode('utf-8'))
                return data
            except json.JSONDecodeError:
                continue
    except Exception as e:
        print(f"Error: {e}")
    return b''.join(chunks)

def receive_full_response_new(sock, buffer_size=8192):
    buffer = bytearray()
    sock.settimeout(10.0)
    try:
        while True:
            chunk = sock.recv(buffer_size)
            if not chunk:
                break
            buffer.extend(chunk)
            if buffer and buffer[-1] in b'} ]\n\r\t':
                try:
                    json.loads(buffer)
                    return buffer
                except json.JSONDecodeError:
                    continue
    except Exception as e:
        print(f"Error: {e}")
    return buffer

def benchmark():
    port = 9999
    payload_size = 5 * 1024 * 1024  # 5MB

    print(f"Benchmarking with {payload_size / 1024 / 1024:.1f} MB payload")

    # Test old method
    start_mock_blender(port, payload_size)
    time.sleep(0.1)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('localhost', port))
    sock.sendall(b'{"type": "test"}')

    start_time = time.time()
    receive_full_response_old(sock)
    end_time = time.time()
    print(f"Old method took: {end_time - start_time:.4f} seconds")
    sock.close()

    # Test new method
    start_mock_blender(port, payload_size)
    time.sleep(0.1)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('localhost', port))
    sock.sendall(b'{"type": "test"}')

    start_time = time.time()
    receive_full_response_new(sock)
    end_time = time.time()
    print(f"New method took: {end_time - start_time:.4f} seconds")
    sock.close()

if __name__ == "__main__":
    benchmark()

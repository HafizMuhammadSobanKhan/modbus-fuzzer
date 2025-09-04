import socket

def send_packet(ip, port, packet, timeout=1.5):
    """
    Sends a Modbus TCP packet to the specified IP and port.
    Returns the response (or error message as bytes).
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            s.connect((ip, port))
            s.sendall(packet)

            response = s.recv(1024)
            return response if response else b"ERROR: Empty response"

    except socket.timeout:
        return b"ERROR: Timeout"
    except ConnectionRefusedError:
        return b"ERROR: Connection refused"
    except Exception as e:
        return f"ERROR: {e}".encode()

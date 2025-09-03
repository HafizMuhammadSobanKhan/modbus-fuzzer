import socket
import threading
import time
import os

HOST = "0.0.0.0"   # Listen on all interfaces
PORT = 5020        # Use a safe, non-root port

def handle_client(conn, addr):
    print(f"[+] Connection from {addr}")

    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break

            print(f"[>] Received: {data.hex()}")

            # Simulate crash if packet contains 0xFF
            if b'\xff' in data:
                print("[!] Simulated crash triggered! No response sent.")

                # Save crash-inducing input
                os.makedirs("logs/crash_inputs", exist_ok=True)
                timestamp = str(int(time.time()))
                crash_file = f"logs/crash_inputs/crash_{timestamp}.bin"

                with open(crash_file, "wb") as f:
                    f.write(data)

                print(f"[💾] Crash input saved to {crash_file}")
                conn.close()
                return

            # Dummy Modbus error response: function code + 0x80, error code 0x02
            response = bytearray()
            response += data[0:4]      # Transaction ID + Protocol ID
            response += b'\x00\x03'    # Length = 3 bytes
            response += data[6:7]      # Unit ID
            response += b'\x83\x02'    # Function code + exception code

            conn.sendall(response)
            print(f"[<] Sent: {response.hex()}")

    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        conn.close()
        print(f"[-] Disconnected {addr}")

def start_server():
    print(f"[*] Starting dummy Modbus TCP server on {HOST}:{PORT}")
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)

    try:
        while True:
            conn, addr = server.accept()
            threading.Thread(target=handle_client, args=(conn, addr)).start()
    except KeyboardInterrupt:
        print("\n[!] Server shutting down.")
    finally:
        server.close()

if __name__ == "__main__":
    start_server()

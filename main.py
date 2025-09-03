import json
from core import builder, mutator, sender, logger

def load_config(path="config/config.json"):
    with open(path) as f:
        return json.load(f)

def main():
    config = load_config()

    ip = config["target_ip"]
    port = config["target_port"]
    timeout = config.get("timeout", 1.5)
    fuzz_count = config.get("fuzz_count", 100)

    print(f"[*] Starting Modbus TCP fuzzer for {ip}:{port} — {fuzz_count} iterations.\n")

    for i in range(fuzz_count):
        try:
            # Step 1: Build valid packet
            pkt = builder.build_read_holding_registers_request(trans_id=i)

            # Step 2: Mutate packet
            mutated = mutator.mutate_packet(pkt)

            # Step 3: Send and receive
            resp = sender.send_packet(ip, port, mutated, timeout)

            # Step 4: Log
            logger.log_packet(mutated, resp)

            # Step 5: Feedback to user
            print(f"[+] Sent #{i+1} | Response: {resp.hex() if isinstance(resp, bytes) else resp}")

        except Exception as e:
            print(f"[!] Error on iteration #{i+1}: {e}")

if __name__ == "__main__":
    main()

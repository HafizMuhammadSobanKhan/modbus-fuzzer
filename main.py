import json
import random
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

    # === Builder functions with standard + fuzzed variants ===
    builder_functions = [
        builder.build_read_coils_request,                             # 0x01
        builder.build_read_discrete_inputs_request,                  # 0x02
        builder.build_read_holding_registers_request,                # 0x03
        builder.build_read_input_registers_request,                  # 0x04
        builder.build_write_single_coil_request,                     # 0x05
        builder.build_write_single_register_request,                 # 0x06
        builder.build_write_multiple_coils_request,                  # 0x0F
        builder.build_write_multiple_registers_request,              # 0x10

        # Fuzzed variants for complex functions
        builder.build_fuzzed_mask_write_register_request,            # 0x16
        builder.build_fuzzed_read_write_multiple_registers_request,  # 0x17
        builder.build_fuzzed_read_fifo_queue_request,                # 0x18
        builder.build_fuzzed_read_file_record_request,               # 0x14
        builder.build_fuzzed_write_file_record_request,              # 0x15
        builder.build_fuzzed_read_device_identification_request      # 0x2B/0x0E
    ]

    for i in range(fuzz_count):
        try:
            build_fn = random.choice(builder_functions)
            pkt = build_fn(trans_id=i)
            mutated = mutator.mutate_packet(pkt)
            resp = sender.send_packet(ip, port, mutated, timeout)
            logger.log_packet(mutated, resp)
            func_code = pkt[7] if len(pkt) > 7 else 0x00
            print(f"[+] Sent #{i+1} | Function: {func_code:#04x} | Response: {resp.hex() if isinstance(resp, bytes) else resp}")
        except Exception as e:
            print(f"[!] Error on iteration #{i+1}: {e}")


if __name__ == "__main__":
    main()

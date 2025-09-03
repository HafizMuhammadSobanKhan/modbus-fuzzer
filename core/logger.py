import os
import csv
from datetime import datetime
from core.pretty_printer import format_parsed_packet

# === Setup logging directory ===
os.makedirs("logs", exist_ok=True)

# === Generate filenames ===
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
TXT_LOG_FILE = f"logs/fuzz_log_{timestamp}.txt"
CSV_LOG_FILE = "logs/fuzz_log.csv"  # Same CSV file for all sessions

# === Write header to TXT file ===
with open(TXT_LOG_FILE, "w") as f_txt:
    f_txt.write(f"=== Fuzzing Session Started: {timestamp} ===\n\n")

# === Logging Function ===
def log_packet(packet: bytes, response: bytes):
    """
    Logs to:
    - TXT: detailed parsed log (with labels and structure)
    - CSV: timestamp, sent hex, received hex (only 3 fields)
    """
    time_str = datetime.now().isoformat(timespec='seconds')

    # Raw hex values
    packet_hex = packet.hex()
    response_hex = response.hex() if isinstance(response, bytes) else str(response)

    # Parsed fields (for TXT only)
    parsed_sent = format_parsed_packet(packet, label="Parsed Sent Packet")
    parsed_resp = format_parsed_packet(response, label="Parsed Response Packet")

    # === TXT LOG ===
    with open(TXT_LOG_FILE, "a") as f_txt:
        f_txt.write(f"[{time_str}]\n")
        f_txt.write(f"[>] Sending Packet      : {packet_hex}\n")
        f_txt.write(f"[>] Packet (Parsed)     :\n{parsed_sent}\n")
        f_txt.write(f"[<] Response Received   : {response_hex}\n")
        f_txt.write(f"[<] Response (Parsed)   :\n{parsed_resp}\n")
        f_txt.write("-" * 72 + "\n\n")

    # === CSV LOG ===
    with open(CSV_LOG_FILE, "a", newline='') as f_csv:
        writer = csv.writer(f_csv)
        writer.writerow([time_str, packet_hex, response_hex])

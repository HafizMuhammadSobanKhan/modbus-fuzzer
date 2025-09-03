import os
import csv
from datetime import datetime
from core.pretty_printer import format_parsed_packet

# Ensure logs directory exists
os.makedirs("logs", exist_ok=True)

# Timestamped TXT file per run
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
TXT_LOG_FILE = f"logs/fuzz_log_{timestamp}.txt"

# Shared CSV file across runs
CSV_LOG_FILE = "logs/fuzz_log.csv"

# Write header to TXT file
with open(TXT_LOG_FILE, "w") as f:
    f.write(f"=== Fuzzing Session: {timestamp} ===\n\n")

def log_packet(packet: bytes, response: bytes):
    """
    Logs packet data in both CSV and human-readable TXT:
    - CSV: timestamp, sent_hex, response_hex
    - TXT: parsed fields and raw hex (with labels)
    """
    time_str = datetime.now().isoformat(timespec='seconds')
    packet_hex = packet.hex()
    response_hex = response.hex() if isinstance(response, bytes) else str(response)

    # === Write to CSV ===
    with open(CSV_LOG_FILE, "a") as f_csv:
        writer = csv.writer(f_csv)
        writer.writerow([time_str, packet_hex, response_hex])

    # === Write to TXT ===
    with open(TXT_LOG_FILE, "a") as f_txt:
        f_txt.write(f"[{time_str}]\n")
        f_txt.write(f"Raw Sent     : {packet_hex}\n")
        f_txt.write(format_parsed_packet(packet, label="Parsed Sent Packet") + "\n")
        f_txt.write(f"Raw Response : {response_hex}\n")
        f_txt.write(format_parsed_packet(response, label="Parsed Response Packet") + "\n")
        f_txt.write("\n")

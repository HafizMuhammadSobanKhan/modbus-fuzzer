def parse_modbus_packet(packet: bytes):
    """
    Parse Modbus TCP packet into named fields.
    Handles both requests and error responses.
    """
    if len(packet) < 7:
        return {"error": "Packet too short"}

    fields = {}
    fields["Transaction ID"] = f"0x{packet[0:2].hex()}"
    fields["Protocol ID"] = f"0x{packet[2:4].hex()}"
    fields["Length"] = f"{int.from_bytes(packet[4:6], 'big')}"
    fields["Unit ID"] = f"0x{packet[6]:02x}"

    # If Function Code is available
    if len(packet) >= 8:
        fields["Function Code"] = f"0x{packet[7]:02x}"

    # If it's a Modbus Exception Response (≥ 9 bytes)
    if len(packet) >= 9 and (packet[7] & 0x80):
        fields["Exception Code"] = f"0x{packet[8]:02x}"

    # If it's a standard request or successful response (≥12 bytes)
    if len(packet) >= 12:
        fields["Start Address"] = f"0x{packet[8:10].hex()}"
        fields["Quantity"] = f"0x{packet[10:12].hex()}"

    return fields


def format_parsed_packet(packet: bytes, label="Packet"):
    """
    Pretty-print parsed Modbus TCP packet fields.
    """
    parsed = parse_modbus_packet(packet)
    if "error" in parsed:
        return f"{label}: [Invalid or Short Packet] {packet.hex()}"

    lines = [f"{label}:"]
    for key, val in parsed.items():
        lines.append(f"  {key:<16}: {val}")
    return "\n".join(lines)

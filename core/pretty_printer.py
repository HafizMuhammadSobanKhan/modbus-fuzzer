def parse_modbus_packet(packet: bytes):
    """
    Parse a Modbus TCP packet into named fields.
    Handles both requests and responses.
    """
    fields = {}
    if not isinstance(packet, (bytes, bytearray)) or len(packet) < 7:
        return {"error": "Packet too short or invalid"}

    try:
        fields["Transaction ID"] = f"0x{int.from_bytes(packet[0:2], 'big'):04x}"
        fields["Protocol ID"]    = f"0x{int.from_bytes(packet[2:4], 'big'):04x}"
        fields["Length"]         = f"{int.from_bytes(packet[4:6], 'big')}"
        fields["Unit ID"]        = f"0x{packet[6]:02x}"

        if len(packet) >= 8:
            func_code = packet[7]
            fields["Function Code"] = f"0x{func_code:02x}"

            if func_code & 0x80 and len(packet) >= 9:
                fields["Exception Code"] = f"0x{packet[8]:02x}"
            elif len(packet) >= 12:
                fields["Start Address"] = f"0x{int.from_bytes(packet[8:10], 'big'):04x}"
                fields["Quantity"]      = f"0x{int.from_bytes(packet[10:12], 'big'):04x}"

    except Exception as e:
        fields["error"] = f"Parsing error: {e}"

    return fields


def format_parsed_packet(packet: bytes, label="Parsed Packet"):
    """
    Return a human-readable string of parsed Modbus TCP packet fields.
    """
    parsed = parse_modbus_packet(packet)
    if "error" in parsed:
        return f"{label}:\n  [!] {parsed['error']}"

    lines = [f"{label}:"]
    for key, val in parsed.items():
        lines.append(f"  {key:<16}: {val}")
    return "\n".join(lines)

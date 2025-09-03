import random
import struct

def mutate_packet(packet: bytes) -> bytes:
    """
    Applies intelligent field-aware mutations to a Modbus TCP request packet.
    Assumes standard Modbus TCP header layout (7 bytes) + PDU (Function Code + Data).
    Supports requests like: Read Coils, Holding Registers, etc.
    """
    if len(packet) < 12:
        # Too short to be a valid Modbus request (MBAP + PDU)
        return packet

    packet = bytearray(packet)

    # --- Define mutation logic ---
    def mutate_field(start, length, strategy="random"):
        if strategy == "random":
            for i in range(length):
                packet[start + i] = random.randint(0, 255)

        elif strategy == "flip":
            for i in range(length):
                packet[start + i] ^= 0xFF  # bit flip

        elif strategy == "edge":
            edge_values = [0x00, 0x01, 0x7F, 0x80, 0xFE, 0xFF]
            for i in range(length):
                packet[start + i] = random.choice(edge_values)

        elif strategy == "zero":
            for i in range(length):
                packet[start + i] = 0x00

        elif strategy == "inc":
            val = int.from_bytes(packet[start:start+length], byteorder='big')
            val = (val + 1) % (2 ** (8 * length))
            packet[start:start+length] = val.to_bytes(length, 'big')

        elif strategy == "dec":
            val = int.from_bytes(packet[start:start+length], byteorder='big')
            val = (val - 1) % (2 ** (8 * length))
            packet[start:start+length] = val.to_bytes(length, 'big')

    # --- Define fields to mutate (Modbus TCP Standard Header + Function-specific) ---
    mutation_targets = [
        ("Transaction ID", 0, 2, ["flip", "random"]),
        ("Protocol ID", 2, 2, ["flip", "zero"]),
        ("Length", 4, 2, ["random", "edge"]),
        ("Unit ID", 6, 1, ["random", "edge"]),
        ("Function Code", 7, 1, ["random", "edge", "flip"]),
        ("Start Address", 8, 2, ["random", "edge", "zero", "inc", "dec"]),
        ("Quantity", 10, 2, ["random", "edge", "zero", "inc"]),
        # You can add function-specific fields here (e.g. byte count, payload)
    ]

    # --- Select 1 to 3 random fields to mutate ---
    selected_fields = random.sample(mutation_targets, random.randint(1, 3))

    for name, offset, size, strategies in selected_fields:
        strategy = random.choice(strategies)
        mutate_field(offset, size, strategy)

    return bytes(packet)

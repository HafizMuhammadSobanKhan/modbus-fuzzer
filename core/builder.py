import struct
from core.constants import FUNCTION_CODES

def build_read_holding_registers_request(
    trans_id: int = 1,
    unit_id: int = 1,
    start_addr: int = 0x0000,
    quantity: int = 1
) -> bytes:
    """
    Builds a valid Modbus TCP Read Holding Registers request (Function Code 0x03).

    Packet Structure:
    - MBAP Header (7 bytes):
        - Transaction ID : 2 bytes
        - Protocol ID    : 2 bytes (always 0x0000)
        - Length         : 2 bytes (remaining bytes = Unit ID + PDU)
        - Unit ID        : 1 byte
    - PDU (5 bytes):
        - Function Code  : 1 byte
        - Start Address  : 2 bytes
        - Quantity       : 2 bytes
    """
    if not (0 <= trans_id <= 0xFFFF):
        raise ValueError("Transaction ID must be between 0 and 65535")
    if not (0 <= unit_id <= 0xFF):
        raise ValueError("Unit ID must be between 0 and 255")
    if not (0 <= start_addr <= 0xFFFF):
        raise ValueError("Start address must be between 0 and 65535")
    if not (1 <= quantity <= 0x7D):  # Modbus limit: max 125 registers
        raise ValueError("Quantity must be between 1 and 125")

    proto_id = 0x0000
    func_code = FUNCTION_CODES["READ_HOLDING_REGISTERS"]

    # Length = Unit ID (1) + Function Code (1) + Start Address (2) + Quantity (2)
    length = 1 + 1 + 2 + 2

    # MBAP Header + PDU
    packet = struct.pack(">HHHBBHH",
                         trans_id,      # Transaction ID
                         proto_id,      # Protocol ID
                         length,        # Length
                         unit_id,       # Unit Identifier
                         func_code,     # Function Code
                         start_addr,    # Starting Register Address
                         quantity)      # Number of Registers to Read

    return packet

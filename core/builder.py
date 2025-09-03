import struct
from core.constants import FUNCTION_CODES
import random
from struct import pack


def build_mbap_header(trans_id, proto_id, length, unit_id):
    return struct.pack(">HHHB", trans_id, proto_id, length, unit_id)


# === Function Code 0x01: Read Coils ===
def build_read_coils_request(trans_id=1, unit_id=1, start_addr=0x0000, quantity=1):
    func_code = FUNCTION_CODES["READ_COILS"]
    pdu = struct.pack(">BHH", func_code, start_addr, quantity)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x02: Read Discrete Inputs ===
def build_read_discrete_inputs_request(trans_id=1, unit_id=1, start_addr=0x0000, quantity=1):
    func_code = FUNCTION_CODES["READ_DISCRETE_INPUTS"]
    pdu = struct.pack(">BHH", func_code, start_addr, quantity)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x03: Read Holding Registers ===
def build_read_holding_registers_request(trans_id=1, unit_id=1, start_addr=0x0000, quantity=1):
    func_code = FUNCTION_CODES["READ_HOLDING_REGISTERS"]
    pdu = struct.pack(">BHH", func_code, start_addr, quantity)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x04: Read Input Registers ===
def build_read_input_registers_request(trans_id=1, unit_id=1, start_addr=0x0000, quantity=1):
    func_code = FUNCTION_CODES["READ_INPUT_REGISTERS"]
    pdu = struct.pack(">BHH", func_code, start_addr, quantity)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x05: Write Single Coil ===
def build_write_single_coil_request(trans_id=1, unit_id=1, output_addr=0x0000, value=True):
    func_code = FUNCTION_CODES["WRITE_SINGLE_COIL"]
    output_value = 0xFF00 if value else 0x0000
    pdu = struct.pack(">BHH", func_code, output_addr, output_value)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x06: Write Single Register ===
def build_write_single_register_request(trans_id=1, unit_id=1, reg_addr=0x0000, value=0x0001):
    func_code = FUNCTION_CODES["WRITE_SINGLE_REGISTER"]
    pdu = struct.pack(">BHH", func_code, reg_addr, value)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x0F: Write Multiple Coils ===
def build_write_multiple_coils_request(trans_id=1, unit_id=1, start_addr=0x0000, coil_values=[1, 0, 1]):
    func_code = FUNCTION_CODES["WRITE_MULTIPLE_COILS"]
    quantity = len(coil_values)
    byte_count = (quantity + 7) // 8
    coil_bytes = bytearray(byte_count)
    for i, bit in enumerate(coil_values):
        if bit:
            coil_bytes[i // 8] |= 1 << (i % 8)

    pdu = struct.pack(">BHHB", func_code, start_addr, quantity, byte_count) + bytes(coil_bytes)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x10: Write Multiple Registers ===
def build_write_multiple_registers_request(trans_id=1, unit_id=1, start_addr=0x0000, values=[0x1234, 0x5678]):
    func_code = FUNCTION_CODES["WRITE_MULTIPLE_REGISTERS"]
    quantity = len(values)
    byte_count = quantity * 2
    registers = struct.pack(f">{quantity}H", *values)
    pdu = struct.pack(">BHHB", func_code, start_addr, quantity, byte_count) + registers
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x16: Mask Write Register ===
def build_mask_write_register_request(trans_id=1, unit_id=1, reg_addr=0x0000, and_mask=0xFF00, or_mask=0x00FF):
    func_code = FUNCTION_CODES["MASK_WRITE_REGISTER"]
    pdu = struct.pack(">BHHH", func_code, reg_addr, and_mask, or_mask)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x17: Read/Write Multiple Registers ===
def build_read_write_multiple_registers_request(trans_id=1, unit_id=1, read_addr=0x0000, read_qty=1, write_addr=0x0001, write_values=[0x4321]):
    func_code = FUNCTION_CODES["READ_WRITE_MULTIPLE_REGISTERS"]
    write_qty = len(write_values)
    byte_count = write_qty * 2
    write_data = struct.pack(f">{write_qty}H", *write_values)
    pdu = struct.pack(">BHHHHB", func_code, read_addr, read_qty, write_addr, write_qty, byte_count) + write_data
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x18: Read FIFO Queue ===
def build_read_fifo_queue_request(trans_id=1, unit_id=1, fifo_addr=0x0000):
    func_code = FUNCTION_CODES["READ_FIFO_QUEUE"]
    pdu = struct.pack(">BH", func_code, fifo_addr)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x2B/0x0E: Read Device Identification ===
def build_read_device_identification_request(trans_id=1, unit_id=1, mei_type=0x0E, read_dev_id_code=0x01, object_id=0x00):
    func_code = FUNCTION_CODES["ENCAP_INTERFACE_TRANSPORT"]
    pdu = struct.pack(">BBBBB", func_code, mei_type, read_dev_id_code, 0x00, object_id)
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu

# === Function Code 0x14: Read File Record ===
def build_read_file_record_request(
    trans_id=1, unit_id=1, file_number=0x0001, record_number=0x0000, record_length=0x0001
):
    func_code = FUNCTION_CODES["READ_FILE_RECORD"]
    # Reference Type = 0x06 (standard)
    reference_type = 0x06
    # Sub-request: Reference Type + File # + Record # + Record Length
    sub_request = struct.pack(">BHHH", reference_type, file_number, record_number, record_length)
    # PDU: Function + Byte Count + Sub-request
    byte_count = len(sub_request)
    pdu = struct.pack(">BB", func_code, byte_count) + sub_request
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# === Function Code 0x15: Write File Record ===
def build_write_file_record_request(
    trans_id=1, unit_id=1, file_number=0x0001, record_number=0x0000, data=[0xAAAA]
):
    func_code = FUNCTION_CODES["WRITE_FILE_RECORD"]
    reference_type = 0x06
    record_length = len(data)
    byte_count = 1 + 2 + 2 + 2 + 2 * record_length  # ref_type + file# + record# + rec_len + data
    data_bytes = struct.pack(f">{record_length}H", *data)
    sub_request = struct.pack(">BHHH", reference_type, file_number, record_number, record_length) + data_bytes
    pdu = struct.pack(">BB", func_code, byte_count) + sub_request
    mbap = build_mbap_header(trans_id, 0x0000, len(pdu), unit_id)
    return mbap + pdu


# ================================
# Randomized variants for fuzzing
# ================================

import random

def build_fuzzed_read_file_record_request(trans_id=1, unit_id=1):
    ref_type = 0x06
    file_num = random.randint(0, 100)
    record_num = random.randint(0, 100)
    record_len = random.randint(1, 10)
    byte_count = 7
    data = pack(">BHHH", ref_type, file_num, record_num, record_len)
    req_data = pack(">BB", FUNCTION_CODES["READ_FILE_RECORD"], byte_count) + data
    header = build_mbap_header(trans_id, 0x0000, len(req_data), unit_id)
    return header + req_data


def build_fuzzed_write_file_record_request(trans_id=1, unit_id=1):
    ref_type = 0x06
    file_num = random.randint(0, 100)
    record_num = random.randint(0, 100)
    record_len = 2
    register_data = b''.join(pack(">H", random.randint(0, 0xFFFF)) for _ in range(record_len))
    data = pack(">BHHH", ref_type, file_num, record_num, record_len) + register_data
    byte_count = len(data)
    req_data = pack(">BB", FUNCTION_CODES["WRITE_FILE_RECORD"], byte_count) + data
    header = build_mbap_header(trans_id, 0x0000, len(req_data), unit_id)
    return header + req_data


def build_fuzzed_mask_write_register_request(trans_id=1, unit_id=1):
    address = random.randint(0x0000, 0xFFFF)
    and_mask = random.randint(0x0000, 0xFFFF)
    or_mask = random.randint(0x0000, 0xFFFF)
    req_data = pack(">BHHH", FUNCTION_CODES["MASK_WRITE_REGISTER"], address, and_mask, or_mask)
    header = build_mbap_header(trans_id, 0x0000, len(req_data), unit_id)
    return header + req_data


def build_fuzzed_read_write_multiple_registers_request(trans_id=1, unit_id=1):
    read_start = random.randint(0x0000, 0x00FF)
    read_qty = random.randint(1, 10)
    write_start = random.randint(0x0000, 0x00FF)
    write_qty = random.randint(1, 10)
    write_data = b''.join(pack(">H", random.randint(0, 0xFFFF)) for _ in range(write_qty))
    byte_count = len(write_data)
    req_data = pack(">BHHHHB", FUNCTION_CODES["READ_WRITE_MULTIPLE_REGISTERS"], read_start, read_qty, write_start, write_qty, byte_count) + write_data
    header = build_mbap_header(trans_id, 0x0000, len(req_data), unit_id)
    return header + req_data


def build_fuzzed_read_fifo_queue_request(trans_id=1, unit_id=1):
    fifo_addr = random.randint(0x0000, 0x00FF)
    req_data = pack(">BH", FUNCTION_CODES["READ_FIFO_QUEUE"], fifo_addr)
    header = build_mbap_header(trans_id, 0x0000, len(req_data), unit_id)
    return header + req_data


def build_fuzzed_read_device_identification_request(trans_id=1, unit_id=1):
    mei_type = 0x0E
    read_dev_id_code = random.choice([0x01, 0x02, 0x03])
    object_id = random.randint(0, 0x7F)
    req_data = pack(">BBBBB", FUNCTION_CODES["ENCAP_INTERFACE_TRANSPORT"], mei_type, read_dev_id_code, 0x00, object_id)
    header = build_mbap_header(trans_id, 0x0000, len(req_data), unit_id)
    return header + req_data

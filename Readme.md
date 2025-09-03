## `README.md`

```markdown
# Modbus TCP Fuzzer

An expert-grade, modular **Modbus TCP Fuzzing Framework** implemented in Python. The system emulates precise Modbus traffic, applies intelligent protocol-aware mutations at specific byte offsets, and analyzes response behavior for anomaly detection and robustness evaluation of SCADA/ICS devices.

---

## Design Objectives

This framework is built to:

- Emulate **standards-compliant** Modbus TCP requests (RFC 1.1b3)
- Apply **field-aware mutations** targeting the MBAP header and PDU
- Send mutated payloads to real or emulated targets over TCP/502
- Parse and persist both **raw and structured logs** of responses
- Detect improper exception handling, malformed responses, or system crashes
- Provide a testbed for **adaptive and stateful fuzzing** (future scope)

---

## Protocol Model: Modbus TCP

Each packet adheres to the Modbus TCP specification:

### MBAP Header (7 bytes)

| Field          | Offset | Size | Description                        |
|----------------|--------|------|------------------------------------|
| Transaction ID | 0      | 2B   | Unique ID per request              |
| Protocol ID    | 2      | 2B   | Always 0x0000 for Modbus TCP       |
| Length         | 4      | 2B   | Bytes following this field         |
| Unit ID        | 6      | 1B   | Modbus slave or broadcast address  |

### PDU (Function Specific)

| Field          | Offset | Size | Example (FC=0x03)                  |
|----------------|--------|------|------------------------------------|
| Function Code  | 7      | 1B   | e.g., 0x03 = Read Holding Registers|
| Start Address  | 8      | 2B   | Register address to read from      |
| Quantity       | 10     | 2B   | Number of registers to read        |

---

## Field-Aware Mutation Engine

Implemented in `core/mutator.py`, the engine performs **targeted mutations** across MBAP and PDU fields. Unlike blind fuzzers, this framework selects **1–3 critical fields per iteration** and applies **semantically valid mutations**.

### Supported Mutation Strategies

| Strategy   | Description                                      |
|------------|--------------------------------------------------|
| `random`   | Replaces bytes with uniformly random values      |
| `flip`     | Bitwise NOT (`^ 0xFF`) for fault injection       |
| `edge`     | Substitutes boundary values (e.g., 0x00, 0xFF)   |
| `zero`     | Forces field to `0x00`                           |
| `inc`/`dec`| Increments or decrements multibyte fields        |

Each run samples these across fields like:

- Transaction ID (0–1)
- Protocol ID (2–3)
- Length (4–5)
- Unit ID (6)
- Function Code (7)
- Start Address (8–9)
- Quantity (10–11)

---

## Project Architecture

```

modbus-fuzzer/
├── core/
│   ├── builder.py         # Valid Modbus packet construction (FC 0x03)
│   ├── mutator.py         # Field-aware mutation logic (protocol offsets)
│   ├── sender.py          # TCP socket layer with error-aware timeout handling
│   ├── logger.py          # Dual-mode logger (parsed TXT + raw CSV)
│   ├── constants.py       # Function codes and protocol constants
│   └── pretty_printer.py  # Field-level packet parsing + formatting
├── config/
│   └── config.json        # Target configuration (IP, port, iterations)
├── logs/                  # Auto-generated fuzz session logs
├── seeds/                 # Optional seed inputs (e.g., read\_03.hex)
├── main.py                # Fuzzing entry point
├── dummy_server.py        # Reference Modbus server for offline testing
├── requirements.txt
└── README.md

````

---

## Configuration: `config/config.json`

```json
{
    "target_ip": "192.168.1.50",
    "target_port": 502,
    "iterations": 10000,
    "timeout": 1.5
}
````

---

## Fuzz Execution Flow

1. `core/builder.py` generates a syntactically valid **Read Holding Registers** packet (`FC=0x03`)
2. `core/mutator.py` selects fields and applies protocol-aligned mutations
3. `core/sender.py` transmits the packet over TCP/502 with exception-safe sockets
4. `core/logger.py` captures both **raw bytes** and **parsed fields** of request and response
5. Logs are persisted in both:

   * `logs/fuzz_log_<timestamp>.txt` (human-readable)
   * `logs/fuzz_log.csv` (machine-readable)

---

## Log Sample

```
[2025-09-03T14:31:48]
Raw Sent     : 0000000000060103ffff0001
Parsed Sent Packet:
  Transaction ID  : 0x0000
  Protocol ID     : 0x0000
  Length          : 6
  Unit ID         : 0x01
  Function Code   : 0x03
  Start Address   : 0xffff
  Quantity        : 0x0001
Raw Response : 0000000000030183
Parsed Response Packet:
  Function Code   : 0x83     ← Error response (FC + 0x80)
  Exception Code  : 0x01     ← Illegal Function
```

This behavior indicates the device received and parsed the request, but deemed it invalid — a sign of graceful handling (non-crash).

---

## Use Cases

* 🔍 **Black-box fuzzing** of ICS/SCADA devices
* 📉 **Stress testing** vendor firmware (modbus slaves, RTUs, PLCs)
* 🔐 **Security regression** during firmware CI/CD
* 🎓 **Research-grade fuzzing** baseline for AI-enhanced frameworks

---

## Dummy Server

For isolated testing, use the built-in `dummy_server.py`, which accepts Modbus TCP requests and simulates basic FC=0x03 behavior without affecting physical hardware.

---

## Getting Started

```bash
# Install dependencies
pip install -r requirements.txt

# Start fuzzing
python3 main.py

# (Optional) Run dummy server in another terminal
python3 dummy_server.py
```

---

## Crash Detection and Replay (To Be Added)

> Future versions will implement:
>
> * **Crash-reproducing corpus saving**
> * Replay mode for **root-cause analysis**
> * Integration with coverage and ASAN hooks (for emulated firmware)

---

## Reference

* [Modbus Application Protocol v1.1b3 (PDF)](https://www.modbus.org/docs/Modbus_Application_Protocol_V1_1b3.pdf)

---

## Author

**Soban**


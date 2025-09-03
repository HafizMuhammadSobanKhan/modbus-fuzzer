## `README.md`

```markdown
# ⚡ Modbus TCP Fuzzer

An expert-grade, modular **Modbus TCP fuzzing framework** implemented in Python.  
The framework emulates precise Modbus traffic, applies **protocol-aware mutations** at specific byte offsets, and analyzes response behavior to evaluate the robustness of SCADA/ICS devices.

---

## 🎯 Design Objectives

This framework is designed to:

- Emulate **standards-compliant** Modbus TCP requests ([Spec v1.1b3](https://www.modbus.org/docs/Modbus_Application_Protocol_V1_1b3.pdf))  
- Apply **field-aware mutations** to MBAP headers and PDUs  
- Transmit fuzzed payloads to real or emulated targets over TCP/502  
- Log responses in both **human-readable** and **machine-readable** formats  
- Detect improper exception handling, malformed responses, or device crashes  
- Provide a foundation for **adaptive and stateful fuzzing** (future scope)  

---

## 🔐 Modbus TCP Protocol Model

### MBAP Header (7 bytes)

| Field          | Offset | Size | Description                        |
|----------------|--------|------|------------------------------------|
| Transaction ID | 0      | 2B   | Unique ID per request              |
| Protocol ID    | 2      | 2B   | Always `0x0000` for Modbus TCP     |
| Length         | 4      | 2B   | Number of bytes to follow          |
| Unit ID        | 6      | 1B   | Modbus slave or broadcast address  |

### PDU (Function-Specific)

| Field          | Offset | Size | Example (FC = 0x03)                |
|----------------|--------|------|------------------------------------|
| Function Code  | 7      | 1B   | `0x03` = Read Holding Registers    |
| Start Address  | 8      | 2B   | Starting register address          |
| Quantity       | 10     | 2B   | Number of registers to read        |

---

## 🔄 Mutation Engine

Implemented in `core/mutator.py`, the engine applies **targeted mutations** across MBAP and PDU fields.  
Unlike blind fuzzers, this framework mutates **critical fields** using **semantically valid strategies**.

### Supported Strategies

| Strategy   | Description                                      |
|------------|--------------------------------------------------|
| `random`   | Replace field bytes with random values           |
| `flip`     | Bitwise NOT (`^ 0xFF`) fault injection           |
| `edge`     | Use boundary values (e.g., `0x00`, `0xFF`)       |
| `zero`     | Force field to `0x00`                            |
| `inc/dec`  | Increment/decrement multibyte fields             |

---

## 🏗️ Project Structure

```

modbus-fuzzer/
├── core/
│   ├── builder.py         # Builds valid Modbus packets
│   ├── mutator.py         # Field-aware mutation logic
│   ├── sender.py          # TCP socket layer with timeout handling
│   ├── logger.py          # Logs responses (TXT + CSV)
│   ├── constants.py       # Function codes & protocol constants
│   └── pretty\_printer.py  # Parses packets for readable logs
├── config/
│   └── config.json        # Target configuration
├── logs/                  # Fuzz session logs
├── seeds/                 # Optional seed inputs
├── main.py                # Entry point for fuzzing
├── dummy\_server.py        # Simulated Modbus server
├── requirements.txt
└── README.md

````

---

## ⚙️ Configuration

Edit `config/config.json`:

```json
{
  "target_ip": "192.168.1.50",
  "target_port": 502,
  "iterations": 10000,
  "timeout": 1.5
}
````

---

## ▶️ Fuzzing Workflow

1. **Packet Generation** → `core/builder.py` builds a valid Read Holding Registers (`FC=0x03`) request
2. **Mutation** → `core/mutator.py` alters MBAP/PDU fields
3. **Transmission** → `core/sender.py` sends packets over TCP/502
4. **Logging** → `core/logger.py` records raw + parsed request/response
5. **Persistence** → Logs saved as:

   * `logs/fuzz_log_<timestamp>.txt` (human-readable)
   * `logs/fuzz_log.csv` (machine-readable)

---

## 📝 Example Log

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
  Function Code   : 0x83  ← Error (FC + 0x80)
  Exception Code  : 0x01  ← Illegal Function
```

This shows the device handled the malformed request gracefully (error response instead of crash).

---

## 📌 Use Cases

* 🔍 **Black-box fuzzing** of ICS/SCADA devices
* 📉 **Stress testing** PLC/RTU firmware implementations
* 🔐 **Security regression** in CI/CD pipelines
* 🎓 **Research** into AI-augmented fuzzing frameworks

---

## 🖥️ Dummy Server

For safe testing, run the included reference server:

```bash
python3 dummy_server.py
```

It simulates basic `FC=0x03` behavior without touching real devices.

---

## 🚀 Getting Started

```bash
# Install dependencies
pip install -r requirements.txt

# Run fuzzer
python3 main.py

# (Optional) Run dummy server
python3 dummy_server.py
```

---

## 🛠️ Future Enhancements

* 📂 Crash corpus collection + replay mode
* 📊 Coverage-guided fuzzing with ASAN/QEMU hooks
* 🤖 Adaptive fuzzing with AI/ML integration

---

## 📖 Reference

* [Modbus Application Protocol v1.1b3 (PDF)](https://www.modbus.org/docs/Modbus_Application_Protocol_V1_1b3.pdf)

---

## 👤 Author

**Hafiz Muhammad Soban Khan**

```

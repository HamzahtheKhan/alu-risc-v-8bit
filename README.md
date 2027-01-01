# 8-bit ALU in C (RISC-V-style operations)

An 8-bit Arithmetic Logic Unit (ALU) written in C, with an automated Python test.

I wanted to understand how computation happens at the hardware level. The operations follow RISC-V integer instructions (ADD, SUB, AND, OR, XOR, SLL, SRL), shrunk to 8 bits. RISC-V itself has no status flags; this project adds Zero, Negative, Carry and Overflow flags, as many other processor designs do, to show how each one is detected.

---

## About RISC-V

RISC-V (pronounced "risk five") is an open, royalty-free instruction set: the list of basic commands a processor understands. It began at UC Berkeley in 2010, and anyone can build a chip that uses it.

How this project compares with the standard:

| | RISC-V (RV32I base) | This ALU |
| :--- | :--- | :--- |
| Data width | 32 bits | 8 bits |
| Shift amount | lowest 5 bits | lowest 3 bits |
| Status flags | none; branch instructions compare registers directly | Z, N, C, V |
| Not included here | `SLT`, `SLTU`, `SRA` (set-less-than and arithmetic right shift) | |

---

## Features

- **Custom C Implementation:** Written entirely in C (`alu.c` and `alu.h`), supporting standard arithmetic, bitwise logic, and shift operations.
- **Hardware Status Flags:** Computes essential processor flags (`Z` for Zero, `N` for Negative, `C` for Carry, and `V` for Overflow) on every operation.
- **Exhaustive Python Test:** `verify_alu.py` compiles `alu.c` and checks all 458,752 combinations (7 operations × 256 × 256 inputs) against an independent Python model.

---

## Supported Operations

| Opcode / Type | Operation Name | Description |
| :--- | :--- | :--- |
| `ADD` | Addition | Adds two 8-bit integers with carry & overflow detection |
| `SUB` | Subtraction | Subtracts operand B from A with borrow & overflow detection |
| `AND` | Bitwise AND | Bitwise conjunction |
| `OR` | Bitwise OR | Bitwise disjunction |
| `XOR` | Bitwise XOR | Bitwise exclusive OR |
| `SLL` | Shift Left Logical | Multiplies by powers of 2 (with safe 3-bit shift masking) |
| `SRL` | Shift Right Logical | Divides by powers of 2 |

---

## Run It

Needs `gcc` and Python 3.

```bash
python verify_alu.py          # full test of alu.c
gcc alu.c main.c -o alu_demo  # example operations
./alu_demo
```

The test ends with `Total: 458,752 cases, 0 failures`.

---

## Project Structure

```text
alu-risc-v-8bit/
├── alu.c             # Core ALU implementation
├── alu.h             # Function declarations and opcodes
├── main.c            # Manual test cases and console execution
├── verify_alu.py     # Automated Python verification testbench
└── README.md         # Project documentation
```

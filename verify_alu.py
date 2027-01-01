import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OPS = ["ADD", "SUB", "AND", "OR", "XOR", "SLL", "SRL"]

HARNESS = r"""
#include <stdio.h>
#include "alu.h"

int main(void) {
    for (int op = ALU_ADD; op <= ALU_SRL; op++)
        for (int a = 0; a < 256; a++)
            for (int b = 0; b < 256; b++) {
                alu_out_t o = alu_compute((uint8_t)a, (uint8_t)b, (alu_op_t)op);
                printf("%d %d %d %d %d\n", o.result, o.zero, o.negative, o.carry, o.overflow);
            }
    return 0;
}
"""


def signed(x):
    return x - 256 if x > 127 else x


def expected(a, b, op):
    """Work out the answer from arithmetic rules, not from the C bit tricks."""
    shift = b % 8
    full = {"ADD": a + b, "SUB": a - b, "AND": a & b, "OR": a | b, "XOR": a ^ b,
            "SLL": a * 2**shift, "SRL": a // 2**shift}[op]
    result = full % 256
    carry = (op == "ADD" and full > 255) or (op == "SUB" and full < 0)
    overflow = False
    if op in ("ADD", "SUB"):
        true_value = signed(a) + signed(b) if op == "ADD" else signed(a) - signed(b)
        overflow = not -128 <= true_value <= 127
    return (result, int(result == 0), int(result > 127), int(carry), int(overflow))


def run_c_alu():
    compiler = os.environ.get("CC", "gcc")
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "harness.c"
        program = Path(tmp) / ("harness.exe" if os.name == "nt" else "harness")
        source.write_text(HARNESS)
        subprocess.run([compiler, "-Wall", "-I", str(HERE), str(source), str(HERE / "alu.c"),
                        "-o", str(program)], check=True)
        output = subprocess.run([str(program)], check=True, capture_output=True, text=True).stdout
    return [tuple(map(int, line.split())) for line in output.splitlines()]


def main():
    actual = run_c_alu()
    cases = [(op, a, b) for op in OPS for a in range(256) for b in range(256)]
    if len(actual) != len(cases):
        sys.exit(f"Expected {len(cases)} results from the C program, got {len(actual)}")

    failures = {op: 0 for op in OPS}
    for (op, a, b), got in zip(cases, actual):
        want = expected(a, b, op)
        if got != want:
            if sum(failures.values()) < 5:
                print(f"FAIL {op} a={a} b={b}: got {got}, expected {want} (result, Z, N, C, V)")
            failures[op] += 1

    for op in OPS:
        print(f"{op:3s}: {256 * 256:,} cases, {failures[op]:,} failures")
    total = sum(failures.values())
    print(f"Total: {len(cases):,} cases, {total:,} failures")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()

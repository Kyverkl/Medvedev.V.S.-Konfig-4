"""Instruction set architecture of the educational VM."""

from __future__ import annotations

from dataclasses import dataclass

# Opcode values from the specification (field A, bits 0..6).
OP_CONST = 83
OP_LOAD = 64
OP_STORE = 49
OP_SHL = 121

SIZE_CONST = 5
SIZE_LOAD = 3
SIZE_STORE = 3
SIZE_SHL = 3

OPCODE_MASK = 0x7F
OPCODE_SHIFT = 7

# Memory sizes (instruction and data spaces are separate).
CODE_SIZE = 4096
DATA_SIZE = 4096


@dataclass(frozen=True)
class Instruction:
    """Intermediate representation of one instruction."""

    opcode: int
    operand: int
    size: int

    @property
    def name(self) -> str:
        """Human-readable opcode name."""
        return {
            OP_CONST: "const",
            OP_LOAD: "load",
            OP_STORE: "store",
            OP_SHL: "shl",
        }.get(self.opcode, f"op{self.opcode}")

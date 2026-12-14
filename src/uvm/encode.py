"""Encode / decode instructions to machine bytes."""

from __future__ import annotations

from uvm.isa import (
    OPCODE_MASK,
    OPCODE_SHIFT,
    OP_CONST,
    OP_LOAD,
    OP_SHL,
    OP_STORE,
    SIZE_CONST,
    SIZE_LOAD,
    SIZE_SHL,
    SIZE_STORE,
    Instruction,
)


def encode(instr: Instruction) -> bytes:
    """Pack instruction into little-endian machine bytes."""
    value = (instr.operand << OPCODE_SHIFT) | (
        instr.opcode & OPCODE_MASK
    )
    return value.to_bytes(instr.size, byteorder="little")


def decode_one(data: bytes, offset: int) -> tuple[Instruction, int]:
    """
    Decode one instruction starting at offset.

    Returns (instruction, new_offset).
    """
    if offset >= len(data):
        raise ValueError("unexpected end of code")
    opcode = data[offset] & OPCODE_MASK
    size = _size_for(opcode)
    if offset + size > len(data):
        raise ValueError(
            f"truncated instruction at offset {offset}"
        )
    chunk = data[offset: offset + size]
    value = int.from_bytes(chunk, byteorder="little")
    operand = value >> OPCODE_SHIFT
    return Instruction(opcode, operand, size), offset + size


def decode_all(data: bytes) -> list[Instruction]:
    """Decode a full binary program."""
    result: list[Instruction] = []
    offset = 0
    while offset < len(data):
        instr, offset = decode_one(data, offset)
        result.append(instr)
    return result


def _size_for(opcode: int) -> int:
    """Byte size of an instruction by opcode."""
    mapping = {
        OP_CONST: SIZE_CONST,
        OP_LOAD: SIZE_LOAD,
        OP_STORE: SIZE_STORE,
        OP_SHL: SIZE_SHL,
    }
    if opcode not in mapping:
        raise ValueError(f"unknown opcode: {opcode}")
    return mapping[opcode]

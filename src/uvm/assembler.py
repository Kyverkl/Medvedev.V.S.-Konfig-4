"""Assemble JSON source into IR and machine code."""

from __future__ import annotations

import json
from pathlib import Path

from uvm.encode import encode
from uvm.isa import (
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

OP_MAP = {
    "const": (OP_CONST, SIZE_CONST, "value"),
    "load": (OP_LOAD, SIZE_LOAD, "addr"),
    "store": (OP_STORE, SIZE_STORE, "addr"),
    "shl": (OP_SHL, SIZE_SHL, "addr"),
}


class AssembleError(Exception):
    """Invalid assembler source."""


def load_source(path: str | Path) -> list[dict]:
    """Read JSON assembler program from file."""
    text = Path(path).read_text(encoding="utf-8")
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise AssembleError(f"invalid JSON: {exc}") from exc
    if not isinstance(data, list):
        raise AssembleError("program must be a JSON array")
    return data


def to_ir(source: list[dict]) -> list[Instruction]:
    """Translate JSON instructions to IR list."""
    result: list[Instruction] = []
    for index, item in enumerate(source):
        if not isinstance(item, dict):
            raise AssembleError(
                f"item {index}: expected object"
            )
        result.append(_one(item, index))
    return result


def to_bytes(ir: list[Instruction]) -> bytes:
    """Encode IR list to machine code bytes."""
    chunks = [encode(instr) for instr in ir]
    return b"".join(chunks)


def _one(item: dict, index: int) -> Instruction:
    """Convert one JSON object to Instruction."""
    op = item.get("op")
    if op not in OP_MAP:
        raise AssembleError(
            f"item {index}: unknown op {op!r}"
        )
    opcode, size, field = OP_MAP[op]
    if field not in item:
        raise AssembleError(
            f"item {index}: missing field {field!r}"
        )
    operand = item[field]
    if not isinstance(operand, int) or operand < 0:
        raise AssembleError(
            f"item {index}: {field} must be non-negative int"
        )
    return Instruction(opcode, operand, size)

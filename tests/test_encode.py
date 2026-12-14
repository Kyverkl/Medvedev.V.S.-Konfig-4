"""Tests against specification byte sequences."""

from uvm.encode import encode
from uvm.isa import Instruction, OP_CONST, OP_LOAD, OP_SHL, OP_STORE
from uvm.isa import SIZE_CONST, SIZE_LOAD, SIZE_SHL, SIZE_STORE


def test_const_spec() -> None:
    instr = Instruction(OP_CONST, 391, SIZE_CONST)
    assert list(encode(instr)) == [0xD3, 0xC3, 0x00, 0x00, 0x00]


def test_load_spec() -> None:
    instr = Instruction(OP_LOAD, 457, SIZE_LOAD)
    assert list(encode(instr)) == [0xC0, 0xE4, 0x00]


def test_store_spec() -> None:
    instr = Instruction(OP_STORE, 454, SIZE_STORE)
    assert list(encode(instr)) == [0x31, 0xE3, 0x00]


def test_shl_spec() -> None:
    instr = Instruction(OP_SHL, 242, SIZE_SHL)
    assert list(encode(instr)) == [0x79, 0x79, 0x00]

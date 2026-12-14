"""Assembler IR and full program tests."""

from uvm.assembler import to_bytes, to_ir
from uvm.encode import decode_all


def test_spec_program_ir() -> None:
    source = [
        {"op": "const", "value": 391},
        {"op": "load", "addr": 457},
        {"op": "store", "addr": 454},
        {"op": "shl", "addr": 242},
    ]
    ir = to_ir(source)
    assert [(i.opcode, i.operand) for i in ir] == [
        (83, 391),
        (64, 457),
        (49, 454),
        (121, 242),
    ]


def test_spec_program_bytes() -> None:
    source = [
        {"op": "const", "value": 391},
        {"op": "load", "addr": 457},
        {"op": "store", "addr": 454},
        {"op": "shl", "addr": 242},
    ]
    data = to_bytes(to_ir(source))
    assert list(data) == [
        0xD3, 0xC3, 0x00, 0x00, 0x00,
        0xC0, 0xE4, 0x00,
        0x31, 0xE3, 0x00,
        0x79, 0x79, 0x00,
    ]
    assert len(decode_all(data)) == 4

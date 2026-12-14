"""Assembler IR tests (stage 1)."""

from uvm.assembler import to_ir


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

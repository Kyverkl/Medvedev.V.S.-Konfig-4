"""Interpreter tests stage 3: const load store copy."""

from uvm.assembler import to_bytes, to_ir
from uvm.vm import VirtualMachine


def test_const_store_load() -> None:
    source = [
        {"op": "const", "value": 42},
        {"op": "store", "addr": 5},
        {"op": "const", "value": 0},
        {"op": "load", "addr": 5},
    ]
    vm = VirtualMachine()
    vm.load_and_run(to_bytes(to_ir(source)))
    assert vm.acc == 42
    assert vm.data[5] == 42


def test_copy_array() -> None:
    source = [
        {"op": "load", "addr": 0},
        {"op": "store", "addr": 10},
        {"op": "load", "addr": 1},
        {"op": "store", "addr": 11},
    ]
    vm = VirtualMachine()
    vm.data[0] = 11
    vm.data[1] = 22
    vm.load_and_run(to_bytes(to_ir(source)))
    assert vm.data[10] == 11
    assert vm.data[11] == 22

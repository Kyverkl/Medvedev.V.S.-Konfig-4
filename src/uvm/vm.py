"""Educational VM: memory model and interpreter loop."""

from __future__ import annotations

from uvm.encode import decode_one
from uvm.isa import (
    CODE_SIZE,
    DATA_SIZE,
    OP_CONST,
    OP_LOAD,
    OP_SHL,
    OP_STORE,
)


class VMError(Exception):
    """Runtime error of the virtual machine."""


class VirtualMachine:
    """Accumulator machine with separate code and data memory."""

    def __init__(self) -> None:
        """Initialize empty memories and registers."""
        self.code = bytearray(CODE_SIZE)
        self.data = [0] * DATA_SIZE
        self.acc = 0
        self.pc = 0

    def load_program(self, binary: bytes) -> None:
        """Copy machine code into instruction memory."""
        if len(binary) > CODE_SIZE:
            raise VMError("program too large for code memory")
        self.code[: len(binary)] = binary
        self.pc = 0

    def run(self, code_len: int | None = None) -> None:
        """Execute instructions until end of program."""
        limit = code_len if code_len is not None else len(
            self.code
        )
        # use actual program length stored at load time
        end = getattr(self, "_prog_len", limit)
        while self.pc < end:
            self.step()

    def load_and_run(self, binary: bytes) -> None:
        """Load binary and execute all instructions."""
        self.load_program(binary)
        self._prog_len = len(binary)
        self.pc = 0
        while self.pc < self._prog_len:
            self.step()

    def step(self) -> None:
        """Fetch, decode and execute one instruction."""
        instr, new_pc = decode_one(bytes(self.code), self.pc)
        self.pc = new_pc
        self._execute(instr.opcode, instr.operand)

    def _execute(self, opcode: int, operand: int) -> None:
        """Dispatch opcode."""
        if opcode == OP_CONST:
            self.acc = operand
        elif opcode == OP_LOAD:
            self.acc = self._read(operand)
        elif opcode == OP_STORE:
            self._write(operand, self.acc)
        elif opcode == OP_SHL:
            shift = self._read(operand)
            self.acc = (self.acc << shift) & 0xFFFFFFFF
        else:
            raise VMError(f"unknown opcode {opcode}")

    def _read(self, addr: int) -> int:
        """Read data memory cell."""
        if addr < 0 or addr >= DATA_SIZE:
            raise VMError(f"data address out of range: {addr}")
        return self.data[addr]

    def _write(self, addr: int, value: int) -> None:
        """Write data memory cell."""
        if addr < 0 or addr >= DATA_SIZE:
            raise VMError(f"data address out of range: {addr}")
        self.data[addr] = value & 0xFFFFFFFF

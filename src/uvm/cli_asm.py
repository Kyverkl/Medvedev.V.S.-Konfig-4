"""CLI entry for the assembler."""

from __future__ import annotations

import argparse
import sys

from uvm.assembler import AssembleError, load_source, to_bytes, to_ir
from uvm.encode import encode


def build_parser() -> argparse.ArgumentParser:
    """Create argument parser for assembler."""
    parser = argparse.ArgumentParser(
        prog="uvm-asm",
        description="Assembler for educational VM (variant 18)",
    )
    parser.add_argument(
        "source",
        help="path to JSON assembler source",
    )
    parser.add_argument(
        "output",
        help="path to binary output file",
    )
    parser.add_argument(
        "-t",
        "--test",
        action="store_true",
        help="print IR or bytes for specification tests",
    )
    parser.add_argument(
        "--ir",
        action="store_true",
        help="with -t: print intermediate representation",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Assemble source file to binary."""
    args = build_parser().parse_args(argv)
    try:
        source = load_source(args.source)
        ir = to_ir(source)
        binary = to_bytes(ir)
    except (OSError, AssembleError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    from pathlib import Path
    Path(args.output).write_bytes(binary)
    print(f"assembled {len(ir)} instruction(s)")

    if args.test:
        if args.ir:
            _print_ir(ir)
        else:
            _print_bytes(binary)
    return 0


def _print_ir(ir: list) -> None:
    """Print IR as A/B fields like the specification."""
    for instr in ir:
        print(f"A={instr.opcode}, B={instr.operand}")


def _print_bytes(data: bytes) -> None:
    """Print machine bytes in 0xNN form."""
    parts = ", ".join(f"0x{b:02X}" for b in data)
    print(parts)


if __name__ == "__main__":
    raise SystemExit(main())

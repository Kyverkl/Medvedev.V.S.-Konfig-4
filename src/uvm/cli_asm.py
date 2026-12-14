"""CLI assembler: JSON source to IR (stage 1)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from uvm.assembler import AssembleError, load_source, to_ir


def main(argv: list[str] | None = None) -> int:
    """Build IR and print A/B fields in test mode."""
    parser = argparse.ArgumentParser(prog="uvm-asm")
    parser.add_argument("source", help="JSON source path")
    parser.add_argument("output", help="output path")
    parser.add_argument(
        "-t", "--test", action="store_true", help="test output"
    )
    parser.add_argument(
        "--ir", action="store_true", help="print IR fields"
    )
    args = parser.parse_args(argv)
    try:
        ir = to_ir(load_source(args.source))
    except (OSError, AssembleError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    Path(args.output).write_bytes(b"")
    print(f"assembled {len(ir)} instruction(s)")
    if args.test:
        for instr in ir:
            print(f"A={instr.opcode}, B={instr.operand}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

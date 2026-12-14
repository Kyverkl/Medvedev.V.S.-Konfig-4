"""CLI entry for the interpreter."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from uvm.dump import write_csv
from uvm.vm import VMError, VirtualMachine


def build_parser() -> argparse.ArgumentParser:
    """Create argument parser for interpreter."""
    parser = argparse.ArgumentParser(
        prog="uvm-run",
        description="Interpreter for educational VM",
    )
    parser.add_argument(
        "binary",
        help="path to assembled binary program",
    )
    parser.add_argument(
        "dump",
        help="path to CSV memory dump output",
    )
    parser.add_argument(
        "--range",
        default="0:32",
        help="dump address range start:end (inclusive)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Load binary, run VM, write CSV dump."""
    args = build_parser().parse_args(argv)
    try:
        start, end = _parse_range(args.range)
        binary = Path(args.binary).read_bytes()
        vm = VirtualMachine()
        vm.load_and_run(binary)
        write_csv(args.dump, vm.data, start, end)
    except (OSError, VMError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"halt acc={vm.acc}")
    return 0


def _parse_range(text: str) -> tuple[int, int]:
    """Parse start:end range string."""
    parts = text.split(":")
    if len(parts) != 2:
        raise ValueError("range must be start:end")
    return int(parts[0]), int(parts[1])


if __name__ == "__main__":
    raise SystemExit(main())

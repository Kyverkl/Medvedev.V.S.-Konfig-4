"""CSV memory dump helpers."""

from __future__ import annotations

from pathlib import Path


def write_csv(
    path: str | Path,
    memory: list[int],
    start: int,
    end: int,
) -> None:
    """
    Write data memory slice [start, end] inclusive to CSV.

    Format: address,value per line (with header).
    """
    if start < 0 or end < start:
        raise ValueError("invalid dump range")
    lines = ["address,value"]
    last = min(end, len(memory) - 1)
    for addr in range(start, last + 1):
        lines.append(f"{addr},{memory[addr]}")
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")

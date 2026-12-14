#!/bin/bash
set -e
cd "$(dirname "$0")"
cmd="${1:-}"
shift || true
export PYTHONPATH=src
case "$cmd" in
  asm) python -m uvm.cli_asm "$@" ;;
  run) python -m uvm.cli_vm "$@" ;;
  *)
    echo "usage: $0 asm|run ..."
    exit 1
    ;;
esac

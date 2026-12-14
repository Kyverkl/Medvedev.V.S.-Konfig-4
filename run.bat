@echo off
cd /d "%~dp0"
set PYTHONPATH=src
if "%1"=="asm" (
  python -m uvm.cli_asm %2 %3 %4 %5
) else if "%1"=="run" (
  python -m uvm.cli_vm %2 %3 %4 %5
) else (
  echo usage: run.bat asm^|run ...
)

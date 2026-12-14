# UVM — ассемблер и интерпретатор учебной ВМ (вариант 18)

Ассемблер и интерпретатор учебной виртуальной машины (УВМ)
по спецификации практической работы № 3.

## Команды УВМ

| Мнемоника | Opcode | Размер | Описание |
|-----------|--------|--------|----------|
| `const` | 83 | 5 байт | загрузка константы в аккумулятор |
| `load` | 64 | 3 байт | чтение `data[addr]` в аккумулятор |
| `store` | 49 | 3 байт | запись аккумулятора в `data[addr]` |
| `shl` | 121 | 3 байт | `acc = acc << data[addr]` |

Кодирование: little-endian, младшие 7 бит — opcode, остальные — операнд.

## Язык ассемблера (JSON)

```json
[
  {"op": "const", "value": 391},
  {"op": "load", "addr": 457},
  {"op": "store", "addr": 454},
  {"op": "shl", "addr": 242}
]
```

## Сборка и запуск

```bash
# ассемблирование
./run.sh asm examples/spec_tests.json out.bin -t
./run.sh asm examples/spec_tests.json out.bin -t --ir

# интерпретация
./run.sh run out.bin dump.csv --range 0:30

# тесты
PYTHONPATH=src python -m pytest tests/ -v
```

Windows: `run.bat asm ...` / `run.bat run ...`

## Этапы

1. IR из JSON, режим `-t --ir`
2. Машинный код в файл, `-t` печатает байты
3. Интерпретатор: const/load/store, дамп CSV
4. АЛУ: `shl`
5. Поэлементный сдвиг двух векторов длины 9

## Структура

```text
src/uvm/       — исходный код
tests/         — unit-тесты
examples/      — примеры программ
programs/      — тестовая задача (векторы)
run.sh run.bat — запуск
```

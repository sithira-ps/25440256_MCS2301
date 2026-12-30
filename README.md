# MiniLang (MCS2301)

Index number: 25440256
Name: Sithira Senanayake
Submission: individual (no partner)

Variant: d1 = 6, d2 = 6
- `^` is right-associative
- Construct A: modulo `e1 % e2`
- Construct B: `max(e1, e2)` (same row as A, so the next row down)

YouTube video: https://youtu.be/U9QGjBk_hlM

## Requirements

Python 3.10 or later, standard library only. No build step.

## Commands

    python3 minilang.py ast FILE
    python3 minilang.py check FILE
    python3 minilang.py run FILE --scope=static
    python3 minilang.py run FILE --scope=dynamic

## Running the tests

Run every test (the five public ones and mine) and write `results.txt`:

    python3 run_tests.py

Run one folder only:

    python3 run_tests.py tests/public

Run one test by hand, for example `tests/03_scope_a.ml`:

    python3 minilang.py ast tests/03_scope_a.ml
    python3 minilang.py check tests/03_scope_a.ml
    python3 minilang.py run tests/03_scope_a.ml --scope=static
    python3 minilang.py run tests/03_scope_a.ml --scope=dynamic

## Files

- `minilang.py`: command-line entry point
- `minilang_kit/`: lexer, parser, type checker and interpreter
- `variant.txt`, `grammar.ebnf`, `parse_tree.txt`: Task 1
- `tests/`: my test programs, plus `tests/public/` from the course
- `results.txt`: actual output of all tests
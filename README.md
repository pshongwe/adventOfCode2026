# Advent of Code

Solutions and notes for Advent of Code puzzles, organized by day.

Each day has separate `part1.py` and `part2.py` starters. Both fetch the same day's input with `aocd.get_data`.

Install dependencies with `uv sync`, then run a starter with `uv run python day01/part1.py` or `uv run python day01/part2.py`. Repeat with the desired day folder. The `advent-of-code-data` package requires an Advent of Code session token.

Run tests with `uv run python -m unittest discover -s tests`. For TDD, add a failing test for the next behavior, implement it, then refactor while keeping the tests passing. The tests mock input retrieval, so they do not need a session token.

## Days

- [Day 01](day01/)
- [Day 02](day02/)
- [Day 03](day03/)
- [Day 04](day04/)
- [Day 05](day05/)
- [Day 06](day06/)
- [Day 07](day07/)
- [Day 08](day08/)
- [Day 09](day09/)
- [Day 10](day10/)
- [Day 11](day11/)
- [Day 12](day12/)

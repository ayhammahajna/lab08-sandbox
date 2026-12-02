# Uppercase Lines

Place a UTF-8 file named `input.txt` in the project directory, then run:

```sh
uv run python uppercase_lines.py
```

The program writes `result.txt`, replacing it if it exists. Each line starts
with its 1-based number and a colon, as in `1: HELLO`. Blank lines count, and
the program preserves the input's line endings.

Run the tests with `uv run pytest`. The project targets Python 3.13.
Verified the restricted Docker network.

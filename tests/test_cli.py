import subprocess
import sys
from pathlib import Path

import pytest


SCRIPT = Path(__file__).resolve().parents[1] / "uppercase_lines.py"


@pytest.mark.parametrize(
    ("contents", "expected"),
    [
        ("Hello\nworld\n", "1: HELLO\n2: WORLD\n"),
        ("straße\r\n\r\nlast line", "1: STRASSE\r\n2: \r\n3: LAST LINE"),
        ("", ""),
    ],
)
def test_cli(tmp_path, contents, expected):
    (tmp_path / "input.txt").write_bytes(contents.encode("utf-8"))
    result = tmp_path / "result.txt"
    result.write_text("previous output", encoding="utf-8")

    subprocess.run([sys.executable, str(SCRIPT)], cwd=tmp_path, check=True)

    assert result.read_bytes() == expected.encode("utf-8")

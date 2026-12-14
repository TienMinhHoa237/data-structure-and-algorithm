import json
import subprocess
import sys
from pathlib import Path

import pytest

CASES = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", CASES, ids=lambda case: case["name"])
def test_stdout(solution_path, case):
    run = subprocess.run(
        [sys.executable, solution_path.name],
        cwd=solution_path.parent,
        input=case["input"].encode(),
        capture_output=True,
        timeout=3,
    )
    assert run.returncode == 0, run.stderr.decode(errors="replace")
    assert run.stdout == case["output"].encode()

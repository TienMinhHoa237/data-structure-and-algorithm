"""Check submitted solutions and optionally build GitHub Pages."""

import argparse
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]


@dataclass
class Result:
    problem: str
    title: str
    status: str
    passed: int
    total: int
    latex: str
    latex_en: str = ""


def run_pytest(suite):
    with tempfile.TemporaryDirectory() as temporary:
        report = Path(temporary) / "pytest.xml"
        try:
            check = subprocess.run(
                [sys.executable, "-m", "pytest", "-q", "--tb=short",
                 f"--junitxml={report}", str(suite)],
                cwd=ROOT,
                timeout=30,
            )
        except subprocess.TimeoutExpired:
            print("  FAIL pytest: suite exceeded 30 seconds")
            return 0, 0, False
        if not report.is_file():
            print("  FAIL pytest: no test report. Run `uv sync --locked` to install dependencies.")
            return 0, 0, False
        cases = ElementTree.parse(report).findall(".//testcase")
        passed = sum(
            not any(case.find(tag) is not None for tag in ("failure", "error", "skipped"))
            for case in cases
        )
        if check.returncode == 0 and (not cases or passed != len(cases)):
            print("  FAIL pytest: every test must run and pass for a submission")
        return passed, len(cases), check.returncode == 0 and passed == len(cases) and bool(cases)


def render(source, format, *, omit_title=False):
    content = source.read_text(encoding="utf-8")
    if omit_title:
        content = content.partition("\n")[2]
    heading_shift = 2 if format == "latex" else 1
    run = subprocess.run(
        ["pandoc", "--sandbox", f"--from={format}", "--to=html5-raw_html",
         "--mathjax", f"--shift-heading-level-by={heading_shift}"],
        input=content,
        text=True,
        encoding="utf-8",
        capture_output=True,
        timeout=15,
    )
    if run.returncode:
        raise ValueError(f"{source.name}: {run.stderr.strip() or run.returncode}")
    if not run.stdout.strip():
        raise ValueError(f"{source.name}: empty document")
    return run.stdout


def check_problem(problem):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", problem):
        raise ValueError(f"Invalid problem slug: {problem!r}")
    folder = ROOT / "problems" / problem
    statement = folder / "problem.md"
    title = statement.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ").strip()
    suite = ROOT / "tests" / problem
    if not any(suite.glob("test_*.py")):
        raise ValueError(f"{problem}: expected at least one pytest file in tests/{problem}")

    solution, explanation = folder / "solution.py", folder / "explanation.tex"
    english = folder / "explanation.en.tex"
    print(f"[{problem}] {title}", flush=True)
    if not solution.is_file() and not explanation.is_file() and not english.is_file():
        print("  PENDING: no submission")
        return Result(problem, title, "pending", 0, 0, "")
    if not solution.is_file() or not explanation.is_file():
        print("  FAIL: submit solution.py and explanation.tex together")
        return Result(problem, title, "failed", 0, 0, "")

    passed, total, tests_ok = run_pytest(suite)
    latex_en = ""
    try:
        latex = render(explanation, "latex")
        print("  PASS explanation.tex")
        if english.is_file():
            latex_en = render(english, "latex")
            print("  PASS explanation.en.tex")
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        print(f"  FAIL LaTeX: {error}")
        latex = ""
    status = "passed" if tests_ok and latex else "failed"
    return Result(problem, title, status, passed, total, latex, latex_en)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("problem", nargs="?", help="Test just this problem")
    parser.add_argument("--site-dir", type=Path, help="Build the static site after tests pass")
    parser.add_argument("--github", action="store_true", help="Read solver metadata from GitHub")
    args = parser.parse_args()
    if args.problem and args.site_dir:
        parser.error("Build Pages with the full test suite")
    if args.github and not args.site_dir:
        parser.error("--github requires --site-dir")
    try:
        problems = (
            [args.problem] if args.problem else sorted(
                {path.name for path in (ROOT / "problems").iterdir() if path.is_dir()}
                | {path.parent.name for path in (ROOT / "tests").glob("*/test_*.py")}
            )
        )
        if not problems:
            raise ValueError("No problems found")
        results = [check_problem(problem) for problem in problems]
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with Path(summary).open("a", encoding="utf-8") as output:
                output.write("## Submission checks\n\n")
                for result in results:
                    latex = "PASS" if result.latex else "NOT VERIFIED"
                    python = f"{result.passed}/{result.total}" if result.total else "NOT RUN"
                    output.write(f"- `{result.problem}` — {result.status.upper()}"
                                 f" · Python {python} · LaTeX {latex}\n")
        if any(result.status == "failed" for result in results):
            return 1
        if args.site_dir:
            from .pages import build_site

            build_site(results, args.site_dir, args.github)
    except (OSError, ValueError, RuntimeError, IndexError, ElementTree.ParseError,
            subprocess.SubprocessError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

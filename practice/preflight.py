"""Test the result of merging the current committed branch into a Git ref."""

import argparse
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

from .check import ROOT


def git(*args, check=True):
    return subprocess.run(
        ["git", *args], cwd=ROOT, text=True, capture_output=True, check=check
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", nargs="?", default="origin/main")
    args = parser.parse_args()
    try:
        if git("status", "--porcelain").stdout:
            raise ValueError("Commit your changes before preflight so it tests the PR snapshot.")
        base = git("rev-parse", "--verify", "--end-of-options", f"{args.base}^{{commit}}").stdout.strip()
        merge = git("merge-tree", "--write-tree", base, "HEAD", check=False)
        if merge.returncode:
            if merge.returncode == 1:
                print(f"Merge conflict against {args.base}:\n{merge.stdout.strip()}", file=sys.stderr)
            else:
                print(merge.stderr.strip(), file=sys.stderr)
            return 1
        tree = merge.stdout.splitlines()[0]
        base_tree = git("rev-parse", f"{base}^{{tree}}").stdout.strip()
        if tree == base_tree:
            raise ValueError(f"There are no changes to propose against {args.base}.")

        print(f"No merge conflicts against {args.base}. Testing the merged snapshot.", flush=True)
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            snapshot = folder / "snapshot"
            snapshot.mkdir()
            archive = folder / "tree.tar"
            git("archive", "--format=tar", f"--output={archive}", tree)
            with tarfile.open(archive) as tar:
                tar.extractall(snapshot, filter="data")
            env = os.environ.copy()
            for key in ("PYTHONPATH", "UV_PROJECT_ENVIRONMENT", "VIRTUAL_ENV"):
                env.pop(key, None)
            tests = subprocess.run(
                ["uv", "run", "--locked", "python", "-m", "practice.check"],
                cwd=snapshot,
                env=env,
            )
            if tests.returncode:
                return 1
        print("Preflight passed. The tested branch is ready to open a PR.")
        return 0
    except subprocess.CalledProcessError as error:
        print(error.stderr.strip(), file=sys.stderr)
        return 1
    except (OSError, ValueError, tarfile.TarError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())

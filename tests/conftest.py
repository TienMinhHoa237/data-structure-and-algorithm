import importlib.util
import sys
from typing import List

import pytest


@pytest.fixture
def solution_path(pytestconfig, request):
    slug = request.path.parent.name
    path = pytestconfig.rootpath / "problems" / slug / "solution.py"
    if not path.is_file():
        pytest.skip(f"No submission for {slug}")
    return path


@pytest.fixture
def solution(solution_path, monkeypatch):
    name = f"submission_{solution_path.parent.name.replace('-', '_')}"
    spec = importlib.util.spec_from_file_location(name, solution_path)
    module = importlib.util.module_from_spec(spec)
    # LeetCode provides List to its Python templates.
    module.List = List
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module.Solution()

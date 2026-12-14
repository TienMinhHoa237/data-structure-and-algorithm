import importlib.util
import sys
from typing import List

import pytest

from tests.leetcode import GraphNode, ListNode, RandomNode, TreeNode


@pytest.fixture
def solution_path(pytestconfig, request):
    slug = request.path.parent.name
    path = pytestconfig.rootpath / "problems" / slug / "solution.py"
    if not path.is_file():
        pytest.skip(f"No submission for {slug}")
    return path


@pytest.fixture
def solution_module(solution_path, monkeypatch):
    name = f"submission_{solution_path.parent.name.replace('-', '_')}"
    spec = importlib.util.spec_from_file_location(name, solution_path)
    module = importlib.util.module_from_spec(spec)
    module.List = List
    module.ListNode = ListNode
    module.TreeNode = TreeNode
    if solution_path.parent.name == "0133-clone-graph":
        module.Node = GraphNode
    elif solution_path.parent.name == "0138-copy-list-with-random-pointer":
        module.Node = RandomNode
    monkeypatch.setitem(sys.modules, name, module)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def solution(solution_module):
    return solution_module.Solution()

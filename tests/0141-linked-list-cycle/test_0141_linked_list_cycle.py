import pytest

from tests.leetcode import linked, list_nodes


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([3, 2, 0, -4], 1), True, id="mid-cycle"),
        pytest.param(([1, 2], 0), True, id="links-to-head"),
        pytest.param(([1], -1), False, id="single-no-cycle"),
        pytest.param(([0], 0), True, id="self-loop"),
        pytest.param(([], -1), False, id="empty"),
        pytest.param(([1, 1, 1, 1], -1), False, id="equal-values-no-cycle"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    values, position = args
    head = linked(values)
    nodes = list_nodes(head)
    if position >= 0:
        nodes[-1].next = nodes[position]
    assert solution.hasCycle(head) is expected

import pytest

from tests.leetcode import linked, list_nodes


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3, 4, 5],), 2, id="odd"),
        pytest.param(([1, 2, 3, 4, 5, 6],), 3, id="even"),
        pytest.param(([0],), 0, id="single"),
        pytest.param(([3, 4],), 1, id="two"),
        pytest.param(([5, 5, 5, 5],), 2, id="node-identity-with-duplicates"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    head = linked(args[0])
    nodes = list_nodes(head)
    assert solution.middleNode(head) is nodes[expected]

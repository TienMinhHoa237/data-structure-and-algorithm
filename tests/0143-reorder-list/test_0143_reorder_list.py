import pytest

from tests.leetcode import linked, list_nodes


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3, 4],), [0, 3, 1, 2], id="even"),
        pytest.param(([1, 2, 3, 4, 5],), [0, 4, 1, 3, 2], id="odd"),
        pytest.param(([1],), [0], id="single"),
        pytest.param(([1, 2],), [0, 1], id="two"),
        pytest.param(([0, 0, 0, 0, 0, 0],), [0, 5, 1, 4, 2, 3], id="equal-values"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    head = linked(args[0])
    nodes = list_nodes(head)
    solution.reorderList(head)
    actual = list_nodes(head)
    assert [id(node) for node in actual] == [id(nodes[i]) for i in expected]
    assert [node.val for node in actual] == [args[0][i] for i in expected]

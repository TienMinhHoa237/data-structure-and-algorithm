import pytest

from tests.leetcode import binary_nodes, tree


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1), 3, id="opposite-sides"),
        pytest.param(([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4), 5, id="ancestor-is-input"),
        pytest.param(([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 7, 4), 2, id="same-deep-subtree"),
        pytest.param(([1, 2], 2, 1), 1, id="two-nodes"),
        pytest.param(([1, 5, 2, None, 8, -3], 5, 8), 5, id="not-a-bst"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    values, p, q = args
    root = tree(values)
    nodes = binary_nodes(root)
    assert solution.lowestCommonAncestor(root, nodes[p], nodes[q]) is nodes[expected]

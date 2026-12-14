import pytest

from tests.leetcode import list_nodes, random_linked


@pytest.mark.parametrize(
    "args",
    [
        pytest.param(([[7, None], [13, 0], [11, 4], [10, 2], [1, 0]],), id="sample"),
        pytest.param(([],), id="empty"),
        pytest.param(([[1, 0]],), id="self-reference"),
        pytest.param(([[3, None], [3, 0], [3, 1]],), id="equal-values"),
        pytest.param(([[1, 2], [2, 0], [3, 1]],), id="cross-references"),
    ],
)
def test_examples_and_edges(solution, args):
    pairs = args[0]
    head = random_linked(pairs)
    original = list_nodes(head)
    actual = list_nodes(solution.copyRandomList(head))
    assert list_nodes(head) == original
    assert len(actual) == len(original)
    assert {id(node) for node in actual}.isdisjoint(id(node) for node in original)
    for node, (value, target) in zip(actual, pairs, strict=True):
        assert node.val == value
        assert node.random is (None if target is None else actual[target])
    for node, (value, target) in zip(original, pairs, strict=True):
        assert node.val == value
        assert node.random is (None if target is None else original[target])

import pytest

from tests.leetcode import graph, graph_by_label


@pytest.mark.parametrize(
    "args",
    [
        pytest.param(([[2, 4], [1, 3], [2, 4], [1, 3]],), id="cycle"),
        pytest.param(([[]],), id="isolated"),
        pytest.param(([],), id="empty"),
        pytest.param(([[2, 3], [1, 3], [1, 2]],), id="triangle"),
        pytest.param(([[2, 3, 4], [1], [1], [1]],), id="hub"),
    ],
)
def test_examples_and_edges(solution, args):
    adjacency = args[0]
    head = graph(adjacency)
    original = graph_by_label(head)
    cloned = solution.cloneGraph(head)
    actual = graph_by_label(cloned)
    assert (cloned.val if cloned is not None else None) == (1 if adjacency else None)
    assert actual.keys() == original.keys()
    assert {id(node) for node in actual.values()}.isdisjoint(id(node) for node in original.values())
    for label, node in actual.items():
        assert sorted(neighbor.val for neighbor in node.neighbors) == sorted(adjacency[label - 1])

import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((2, [[1, 0]]), True, id="sample"),
        pytest.param((4, [[1, 0], [2, 0], [3, 1], [3, 2]]), True, id="multiple-valid-orders"),
        pytest.param((6, [[1, 0], [4, 3]]), True, id="independent-components"),
        pytest.param((1, []), True, id="only-course"),
        pytest.param((2, [[0, 1], [1, 0]]), False, id="cycle"),
        pytest.param((5, [[1, 0], [3, 2], [2, 3]]), False, id="disconnected-cycle"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    count, prerequisites = args
    constraints = [tuple(pair) for pair in prerequisites]
    actual = solution.findOrder(count, prerequisites)
    if not expected:
        assert actual == []
        return
    assert sorted(actual) == list(range(count))
    positions = {course: index for index, course in enumerate(actual)}
    assert all(positions[before] < positions[after] for after, before in constraints)

import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            ([['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'ABCCED'),
            True,
            id="sample",
        ),
        pytest.param(
            ([['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'SEE'),
            True,
            id="another-start",
        ),
        pytest.param(
            ([['A', 'B', 'C', 'E'], ['S', 'F', 'C', 'S'], ['A', 'D', 'E', 'E']], 'ABCB'),
            False,
            id="cannot-reuse",
        ),
        pytest.param(([['A', 'B'], ['C', 'D']], 'AD'), False, id="diagonal-not-allowed"),
        pytest.param(([['A']], 'A'), True, id="single"),
        pytest.param(([['a']], 'A'), False, id="case-sensitive"),
        pytest.param(
            ([['A', 'B', 'C', 'E'], ['S', 'F', 'E', 'S'], ['A', 'D', 'E', 'E']],
             'ABCESEEEFS'),
            True,
            id="restore-for-another-path",
        ),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.exist(*args)
    assert actual is expected

import pytest

from tests.leetcode import linked, values_of


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([2, 4, 3], [5, 6, 4]), [7, 0, 8], id="sample"),
        pytest.param(([0], [0]), [0], id="zero"),
        pytest.param(([9, 9, 9], [1]), [0, 0, 0, 1], id="final-carry"),
        pytest.param(([8], [1, 2, 3]), [9, 2, 3], id="unequal-length"),
        pytest.param(
            ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]),
            [8, 9, 9, 9, 0, 0, 0, 1],
            id="multiple-carries",
        ),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.addTwoNumbers(*(linked(values) for values in args))
    assert values_of(actual) == expected

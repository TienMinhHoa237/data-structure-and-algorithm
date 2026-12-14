import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([4, 5, 6, 7, 0, 1, 2], 0), 4, id="sample"),
        pytest.param(([4, 5, 6, 7, 0, 1, 2], 3), -1, id="missing"),
        pytest.param(([1, 2, 3, 4, 5], 5), 4, id="unrotated"),
        pytest.param(([3, 1], 1), 1, id="two-elements"),
        pytest.param(([6, 7, 1, 2, 3], 6), 0, id="first"),
        pytest.param(([1], 0), -1, id="singleton"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.search(*args)
    assert type(actual) is int and actual == expected


def test_every_pivot(solution):
    nums = list(range(-15, 17, 2))
    for pivot in range(len(nums)):
        values = nums[pivot:] + nums[:pivot]
        for target in nums + [0, 19]:
            expected = values.index(target) if target in values else -1
            assert solution.search(values, target) == expected, (values, target)

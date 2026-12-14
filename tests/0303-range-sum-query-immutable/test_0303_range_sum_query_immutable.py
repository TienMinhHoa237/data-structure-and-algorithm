import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            ([-2, 0, 3, -5, 2, -1],),
            [('sumRange', (0, 2), 1), ('sumRange', (2, 5), -1), ('sumRange', (0, 5), -3)],
            id="sample",
        ),
        pytest.param(([4],), [('sumRange', (0, 0), 4), ('sumRange', (0, 0), 4)], id="singleton"),
        pytest.param(
            ([4, -4, 9, -7],),
            [('sumRange', (0, 3), 2), ('sumRange', (1, 1), -4), ('sumRange', (1, 3), -2),
             ('sumRange', (0, 1), 0)],
            id="mixed-boundaries",
        ),
    ],
)
def test_examples_and_edges(solution_module, args, expected):
    instance = solution_module.NumArray(*args)
    for method, operation_args, value in expected:
        actual = getattr(instance, method)(*operation_args)
        if value is None or type(value) is bool:
            assert actual is value, (method, operation_args)
        else:
            assert actual == value, (method, operation_args)


def test_repeated_queries(solution_module):
    nums = [(-1)**i * i for i in range(1, 10_001)]
    array = solution_module.NumArray(nums)
    assert [array.sumRange(0, 9_999) for _ in range(10_000)] == [5_000] * 10_000

import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            (3, [4, 5, 8, 2]),
            [('add', (3,), 4), ('add', (5,), 5), ('add', (10,), 5), ('add', (9,), 8),
             ('add', (4,), 8)],
            id="sample",
        ),
        pytest.param(
            (1, []),
            [('add', (-3,), -3), ('add', (-2,), -2), ('add', (-10,), -2)],
            id="empty-and-k-one",
        ),
        pytest.param(
            (2, [4]),
            [('add', (4,), 4), ('add', (1,), 4), ('add', (9,), 4), ('add', (10,), 9)],
            id="fewer-than-k-before-first",
        ),
        pytest.param(
            (2, [-3, -2, -4]),
            [('add', (-3,), -3), ('add', (0,), -2), ('add', (0,), 0)],
            id="negative",
        ),
    ],
)
def test_examples_and_edges(solution_module, args, expected):
    instance = solution_module.KthLargest(*args)
    for method, operation_args, value in expected:
        actual = getattr(instance, method)(*operation_args)
        if value is None or type(value) is bool:
            assert actual is value, (method, operation_args)
        else:
            assert actual == value, (method, operation_args)

import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            (),
            [('push', (-2,), None), ('push', (0,), None), ('push', (-3,), None),
             ('getMin', (), -3), ('pop', (), None), ('top', (), 0), ('getMin', (), -2)],
            id="sample",
        ),
        pytest.param(
            (),
            [('push', (4,), None), ('push', (1,), None), ('push', (1,), None),
             ('pop', (), None), ('getMin', (), 1), ('pop', (), None), ('getMin', (), 4)],
            id="duplicate-minimum",
        ),
        pytest.param(
            (),
            [('push', (-2147483648,), None), ('push', (2147483647,), None),
             ('getMin', (), -2147483648), ('top', (), 2147483647), ('pop', (), None),
             ('pop', (), None), ('push', (0,), None), ('getMin', (), 0)],
            id="bounds-and-reuse",
        ),
    ],
)
def test_examples_and_edges(solution_module, args, expected):
    instance = solution_module.MinStack(*args)
    for method, operation_args, value in expected:
        actual = getattr(instance, method)(*operation_args)
        if value is None or type(value) is bool:
            assert actual is value, (method, operation_args)
        else:
            assert actual == value, (method, operation_args)

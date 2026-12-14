import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            (),
            [('push', (1,), None), ('push', (2,), None), ('peek', (), 1), ('pop', (), 1),
             ('empty', (), False)],
            id="sample",
        ),
        pytest.param(
            (),
            [('empty', (), True), ('push', (3,), None), ('push', (5,), None),
             ('pop', (), 3), ('push', (2,), None), ('peek', (), 5), ('pop', (), 5),
             ('pop', (), 2), ('empty', (), True)],
            id="interleaved",
        ),
        pytest.param(
            (),
            [('push', (4,), None), ('pop', (), 4), ('push', (6,), None), ('peek', (), 6),
             ('peek', (), 6), ('pop', (), 6), ('empty', (), True)],
            id="reuse",
        ),
    ],
)
def test_examples_and_edges(solution_module, args, expected):
    instance = solution_module.MyQueue(*args)
    for method, operation_args, value in expected:
        actual = getattr(instance, method)(*operation_args)
        if value is None or type(value) is bool:
            assert actual is value, (method, operation_args)
        else:
            assert actual == value, (method, operation_args)

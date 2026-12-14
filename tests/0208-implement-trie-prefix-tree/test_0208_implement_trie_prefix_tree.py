import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            (),
            [('insert', ('apple',), None), ('search', ('apple',), True),
             ('search', ('app',), False), ('startsWith', ('app',), True),
             ('insert', ('app',), None), ('search', ('app',), True)],
            id="sample",
        ),
        pytest.param(
            (),
            [('search', ('a',), False), ('startsWith', ('a',), False),
             ('insert', ('car',), None), ('insert', ('cat',), None),
             ('search', ('cat',), True), ('startsWith', ('ca',), True),
             ('search', ('can',), False)],
            id="empty-and-branches",
        ),
        pytest.param(
            (),
            [('insert', ('a',), None), ('insert', ('a',), None),
             ('insert', ('ab',), None), ('search', ('a',), True),
             ('search', ('ab',), True), ('startsWith', ('abc',), False)],
            id="duplicate-and-extension",
        ),
    ],
)
def test_examples_and_edges(solution_module, args, expected):
    instance = solution_module.Trie(*args)
    for method, operation_args, value in expected:
        actual = getattr(instance, method)(*operation_args)
        if value is None or type(value) is bool:
            assert actual is value, (method, operation_args)
        else:
            assert actual == value, (method, operation_args)

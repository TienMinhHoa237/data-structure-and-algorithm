import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            (2,),
            [('put', (1, 1), None), ('put', (2, 2), None), ('get', (1,), 1),
             ('put', (3, 3), None), ('get', (2,), -1), ('put', (4, 4), None),
             ('get', (1,), -1), ('get', (3,), 3), ('get', (4,), 4)],
            id="sample",
        ),
        pytest.param(
            (2,),
            [('put', (1, 1), None), ('put', (2, 2), None), ('put', (1, 10), None),
             ('put', (3, 3), None), ('get', (1,), 10), ('get', (2,), -1),
             ('get', (3,), 3)],
            id="update-refreshes",
        ),
        pytest.param(
            (1,),
            [('get', (0,), -1), ('put', (0, 0), None), ('get', (0,), 0),
             ('put', (1, 7), None), ('get', (0,), -1), ('get', (1,), 7)],
            id="one-slot",
        ),
        pytest.param(
            (2,),
            [('put', (1, 1), None), ('put', (2, 2), None), ('get', (9,), -1),
             ('put', (3, 3), None), ('get', (1,), -1), ('get', (2,), 2)],
            id="missing-does-not-evict",
        ),
    ],
)
def test_examples_and_edges(solution_module, args, expected):
    instance = solution_module.LRUCache(*args)
    for method, operation_args, value in expected:
        actual = getattr(instance, method)(*operation_args)
        if value is None or type(value) is bool:
            assert actual is value, (method, operation_args)
        else:
            assert actual == value, (method, operation_args)


def test_seeded(solution_module):
    from random import Random

    rng = Random(146)
    cache = solution_module.LRUCache(4)
    expected = {}
    for _ in range(500):
        key = rng.randrange(10)
        if rng.getrandbits(1):
            value = expected.pop(key, None)
            assert cache.get(key) == (-1 if value is None else value), key
            if value is not None:
                expected[key] = value
        else:
            value = rng.randrange(100)
            expected.pop(key, None)
            expected[key] = value
            if len(expected) > 4:
                del expected[next(iter(expected))]
            assert cache.put(key, value) is None

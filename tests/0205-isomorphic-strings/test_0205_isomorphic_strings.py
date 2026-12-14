import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('egg', 'add'), True, id="sample"),
        pytest.param(('foo', 'bar'), False, id="inconsistent"),
        pytest.param(('ab', 'aa'), False, id="many-to-one"),
        pytest.param(('paper', 'title'), True, id="non-local-repeat"),
        pytest.param(('a! a', 'x# x'), True, id="punctuation"),
        pytest.param(('x', 'z'), True, id="single"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.isIsomorphic(*args)
    assert actual is expected

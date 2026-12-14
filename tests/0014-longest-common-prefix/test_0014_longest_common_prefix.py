import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((['flower', 'flow', 'flight'],), 'fl', id="sample"),
        pytest.param((['dog', 'racecar', 'car'],), '', id="absent"),
        pytest.param((['abc', '', 'ab'],), '', id="contains-empty"),
        pytest.param((['solo'],), 'solo', id="single"),
        pytest.param((['alphabet', 'alpha', 'al'],), 'al', id="shortest-last"),
        pytest.param((['aba', 'baba'],), '', id="not-substring"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.longestCommonPrefix(*args)
    assert actual == expected

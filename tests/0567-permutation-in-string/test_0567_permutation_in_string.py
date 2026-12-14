import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('ab', 'eidbaooo'), True, id="sample"),
        pytest.param(('ab', 'eidboaoo'), False, id="sample-negative"),
        pytest.param(('aab', 'caba'), True, id="multiplicity"),
        pytest.param(('aab', 'zzabbzz'), False, id="same-set-wrong-count"),
        pytest.param(('abcd', 'abc'), False, id="pattern-longer"),
        pytest.param(('adc', 'dcda'), True, id="last-window"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.checkInclusion(*args)
    assert actual is expected

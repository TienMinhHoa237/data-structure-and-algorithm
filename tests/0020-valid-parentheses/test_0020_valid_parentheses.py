import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('()[]{}',), True, id="concatenation"),
        pytest.param(('{[()]}',), True, id="nested"),
        pytest.param(('(]',), False, id="different-type"),
        pytest.param(('([)]',), False, id="crossed"),
        pytest.param((']',), False, id="closing-first"),
        pytest.param(('(()',), False, id="remaining-open"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.isValid(*args)
    assert actual is expected

import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            ([['1', '1', '1', '1', '0'], ['1', '1', '0', '1', '0'],
              ['1', '1', '0', '0', '0'], ['0', '0', '0', '0', '0']],),
            1,
            id="one-island",
        ),
        pytest.param(
            ([['1', '1', '0', '0', '0'], ['1', '1', '0', '0', '0'],
              ['0', '0', '1', '0', '0'], ['0', '0', '0', '1', '1']],),
            3,
            id="multiple",
        ),
        pytest.param(([['1', '0'], ['0', '1']],), 2, id="diagonal"),
        pytest.param(([['0', '0'], ['0', '0']],), 0, id="all-water"),
        pytest.param(([['1']],), 1, id="single-land"),
        pytest.param(([['0', '1', '0', '1', '0', '1']],), 3, id="thin-grid"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.numIslands(*args)
    assert type(actual) is int and actual == expected

from interview_prep.graphs.number_of_islands import count_islands


def make(*rows: str) -> list[list[str]]:
    return [list(row) for row in rows]


def test_three_islands() -> None:
    assert count_islands(make("11000", "11000", "00100", "00011")) == 3


def test_empty_grid() -> None:
    assert count_islands([]) == 0
    assert count_islands([[]]) == 0


def test_single_cell() -> None:
    assert count_islands(make("1")) == 1
    assert count_islands(make("0")) == 0


def test_diagonal_is_not_connected() -> None:
    assert count_islands(make("10", "01")) == 2


def test_all_land_is_one_island() -> None:
    assert count_islands(make("111", "111")) == 1


def test_snake_shape_is_one_island() -> None:
    assert count_islands(make("111", "001", "111")) == 1


def test_does_not_modify_input() -> None:
    grid = make("11", "00")
    count_islands(grid)
    assert grid[0][0] == "1"


def test_large_grid_is_fast_and_does_not_recurse() -> None:
    size = 1000
    assert count_islands([["1"] * size for _ in range(size)]) == 1
    checker = [["1" if (r + c) % 2 == 0 else "0" for c in range(size)] for r in range(size)]
    assert count_islands(checker) == size * size // 2

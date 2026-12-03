from interview_prep.stack.daily_temperatures import daily_temperatures


def test_basic_case() -> None:
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [
        1,
        1,
        4,
        2,
        1,
        1,
        0,
        0,
    ]


def test_empty_input() -> None:
    assert daily_temperatures([]) == []


def test_single_day() -> None:
    assert daily_temperatures([50]) == [0]


def test_equal_temperatures_are_not_warmer() -> None:
    assert daily_temperatures([30, 30, 30]) == [0, 0, 0]


def test_decreasing_and_increasing() -> None:
    assert daily_temperatures([3, 2, 1]) == [0, 0, 0]
    assert daily_temperatures([1, 2, 3]) == [1, 1, 0]


def test_negative_temperatures() -> None:
    assert daily_temperatures([-10, -5, 0]) == [1, 1, 0]

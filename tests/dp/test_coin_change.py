from interview_prep.dp.coin_change import min_coins


def test_basic_case() -> None:
    assert min_coins([1, 2, 5], 11) == 3


def test_impossible() -> None:
    assert min_coins([2], 3) == -1


def test_zero_amount_needs_no_coins() -> None:
    assert min_coins([1], 0) == 0


def test_empty_coins_and_negative_amount() -> None:
    assert min_coins([], 5) == -1
    assert min_coins([1], -4) == -1


def test_single_coin_exact_multiple() -> None:
    assert min_coins([5], 20) == 4


def test_greedy_would_fail() -> None:
    assert min_coins([1, 3, 4], 6) == 2


def test_duplicate_coin_values() -> None:
    assert min_coins([2, 2, 5], 7) == 2

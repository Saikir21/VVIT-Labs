import pytest

from calculations import analyze_numbers, calculate_average, count_positive, find_max


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([10, 20, 30], 20),
        ([-4, -2, 0], -2),
        ([1, 2, 2], 5 / 3),
    ],
)
def test_calculate_average(numbers: list[float], expected: float) -> None:
    assert calculate_average(numbers) == pytest.approx(expected)


def test_average_empty_list() -> None:
    with pytest.raises(ValueError):
        calculate_average([])


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([-10, -5, -20], -5),
        ([2, 7, 7], 7),
        ([-4], -4),
    ],
)
def test_find_max(numbers: list[float], expected: float) -> None:
    assert find_max(numbers) == expected


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([-1, 0, 1], 1),
        ([1, 2, 3], 3),
        ([], 0),
    ],
)
def test_count_positive(numbers: list[float], expected: int) -> None:
    assert count_positive(numbers) == expected


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([3, 5, 7], (3, 7, 5)),
        ([-9, -5, -1], (-9, -1, -5)),
        ([-2, 0, 5], (-2, 5, 1)),
        ([4], (4, 4, 4)),
        ([0, 0, 0], (0, 0, 0)),
    ],
    ids=("positive", "negative", "mixed", "single", "zeros"),
)
def test_analyze_numbers(
    numbers: list[float], expected: tuple[float, float, float]
) -> None:
    assert analyze_numbers(numbers) == pytest.approx(expected)


def test_analyze_empty_list() -> None:
    with pytest.raises(ValueError):
        analyze_numbers([])

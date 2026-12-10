def calculate_average(numbers: list[float]) -> float:
    """Return the arithmetic mean of a nonempty list."""
    if not numbers:
        raise ValueError("Для расчёта среднего нужен непустой список.")

    return sum(numbers) / len(numbers)


def find_max(numbers: list[float]) -> float:
    """Return the largest number in a nonempty list."""
    return max(numbers)


def count_positive(numbers: list[float]) -> int:
    """Count numbers strictly greater than zero."""
    return sum(1 for number in numbers if number > 0)


def analyze_numbers(numbers: list[float]) -> tuple[float, float, float]:
    """Return (minimum, maximum, average) for a nonempty list."""
    average = calculate_average(numbers)
    return min(numbers), find_max(numbers), average

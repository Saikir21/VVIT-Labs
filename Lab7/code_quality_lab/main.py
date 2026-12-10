from calculations import analyze_numbers, calculate_average, count_positive, find_max


def main() -> None:
    average = calculate_average([10, 20, 30])
    maximum = find_max([-10, -5, -20])
    positive = count_positive([-1, 0, 1])

    assert average == 20
    assert maximum == -5
    assert positive == 1

    minimum, maximum, average = analyze_numbers([-2, 0, 5])
    print("Три проверки assert пройдены.")
    print(
        f"Анализ [-2, 0, 5]: минимум {minimum}, максимум {maximum}, среднее {average}."
    )


if __name__ == "__main__":
    main()

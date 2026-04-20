from src.even_fibonacci import sum_even_fibonacci


DEFAULT_LIMIT = 4_000_000


def main() -> None:
    total = sum_even_fibonacci(DEFAULT_LIMIT)
    print(f"Sum of even Fibonacci numbers up to {DEFAULT_LIMIT:,}: {total}")


if __name__ == "__main__":
    main()

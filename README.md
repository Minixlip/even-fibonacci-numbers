# Project Euler Problem 2 - Even Fibonacci Numbers

This repository contains a Python solution to the Project Euler problem:
find the sum of the even-valued Fibonacci terms whose value does not exceed 4,000,000.

## Problem

The Fibonacci sequence starts with `1` and `2`, and each new term is created by
adding the previous two terms together:

`1, 2, 3, 5, 8, 13, 21, 34, ...`

For this task, the goal is to add only the even-valued terms while the sequence stays at or below 4,000,000.

## Initial approach

1. Generate Fibonacci numbers up to the limit.

2. Keep only even ones.

3. Add them together.

## Solution

The solution uses a simple loop:

1. Start with the first two Fibonacci numbers.

2. Check whether the current number is even.

3. Add it to a running total if it is even.

4. Move to the next Fibonacci number by updating the previous two values.

## Project structure

- `main.py` contains the program entry point.
- `src/even_fibonacci.py` contains the reusable solution function.
- `tests/test_even_fibonacci.py` contains unit tests.

## How to run

Run the program from the project root:

```
python main.py
```

Expected output:

```
Sum of even Fibonacci numbers up to 4,000,000: 4613732
```

## How to test

Run the test suite with:

```
python -m unittest discover -s tests -v
```

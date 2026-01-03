# Invalid Number Sum Calculator

Solution to calculate the sum of all "invalid numbers" within specified ranges.

## What is an Invalid Number?

A number is considered **invalid** if its string representation has a repeating pattern. Technically, a number `n` is invalid if `str(n)` appears within `str(n) + str(n)` excluding trivial positions (start and end).

### Examples of Invalid Numbers:

| Number | Reason |
|--------|--------|
| `11` | "11" appears in "1**11**1" |
| `22` | "22" appears in "2**22**2" |
| `123123` | "123123" appears in "123**123123**123" |
| `7777` | "7777" appears in "777**7777**777" |

### Examples of Valid Numbers:

| Number | Reason |
|--------|--------|
| `12` | "12" does NOT appear in "1212" (except at trivial positions) |
| `123` | "123" does NOT appear in "123123" (except at trivial positions) |

## Usage

```python
from solution import sum_invalid_numbers

# Define ranges as comma-separated string
ranges = "1-100,200-300"

# Calculate the sum
result = sum_invalid_numbers(ranges)
print(f"Sum of invalid numbers: {result}")
```

### Run Directly

```bash
python solution.py
```

## Functions

### `is_invalid(n: int) -> bool`
Determines if a number is "invalid" using the repeating string property.

```python
is_invalid(11)      # True
is_invalid(123123)  # True
is_invalid(12)      # False
```

### `parse_ranges(input_str: str) -> list[tuple[int, int]]`
Parses a comma-separated range string into a list of tuples.

```python
parse_ranges("1-10,20-30")  # [(1, 10), (20, 30)]
```

### `sum_invalid_numbers(ranges_str: str) -> int`
Calculates the sum of all invalid numbers within the specified ranges.

```python
sum_invalid_numbers("1-100")  # Sum of 11, 22, 33, 44, 55, 66, 77, 88, 99
```

## Algorithm

The algorithm to detect invalid numbers is elegant and efficient:

```python
def is_invalid(n: int) -> bool:
    s = str(n)
    return s in (s + s)[1:-1]
```

**Explanation:**
1. Convert the number to string: `s = "123123"`
2. Concatenate the string with itself: `s + s = "123123123123"`
3. Remove the first and last character: `[1:-1] = "2312312312"`
4. If `s` appears in this result, the number has a repeating pattern

## Requirements

- Python 3.10+

## License

MIT

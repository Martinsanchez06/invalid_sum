def is_invalid(n: int) -> bool:
    s = str(n)
    return s in (s + s)[1:-1]


def parse_ranges(input_str: str) -> list[tuple[int, int]]:
    return [
        (int(r.split('-')[0]), int(r.split('-')[1]))
        for r in input_str.replace('\n', '').replace(' ', '').split(',')
    ]


def sum_invalid_numbers(ranges_str: str) -> int:
    return sum(
        n for start, end in parse_ranges(ranges_str)
        for n in range(start, end + 1)
        if is_invalid(n)
    )


if __name__ == "__main__":
    ranges = """46452718-46482242,16-35,92506028-92574540,1515128146-1515174322,56453-7975
9,74-94,798-971,49-66,601-752,3428-4981,511505-565011,421819-510058,877942-90
1121,39978-50500,9494916094-9494978970,7432846301-7432888696,204-252,90877
2-990423,21425-25165,1030-1285,7685-9644,419-568,474396757-474518094,525250
6279-5252546898,4399342-4505058,311262290-311393585,1895-2772,110695-15099
2,567521-773338,277531-375437,284-364,217936-270837,3365257-3426031,29828-3
6350"""
    
    result = sum_invalid_numbers(ranges)
    print(f"Sum of invalid numbers: {result}")


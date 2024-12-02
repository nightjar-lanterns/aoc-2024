def solve(left: list[int], right: list[int]) -> int:
    return sum(abs(a - b) for a, b in zip(sorted(left), sorted(right)))

"""Problem 1 - Max Product of Three.

Given an array of integers (at least 3), return the maximal product of any
triplet (P, Q, R) with P < Q < R.

The maximum is always one of two products:
  * the three largest numbers, or
  * the two smallest numbers (two negatives) times the largest number.

No sorting is needed: one pass tracks the three largest and two smallest values.
"""


def max_product_of_three(nums):
    """O(n) time, O(1) extra space, no built-in sort/max/min."""
    if len(nums) < 3:
        raise ValueError("need at least 3 numbers")

    # three largest: a >= b >= c, two smallest: x <= y
    a = b = c = None
    x = y = None
    for v in nums:
        if a is None or v > a:
            a, b, c = v, a, b
        elif b is None or v > b:
            b, c = v, b
        elif c is None or v > c:
            c = v

        if x is None or v < x:
            x, y = v, x
        elif y is None or v < y:
            y = v

    product1 = a * b * c
    product2 = x * y * a
    return product1 if product1 > product2 else product2


def max_product_of_three_sorted(nums):
    """Reference version: bubble sort, then compare the two candidates. O(n^2)."""
    if len(nums) < 3:
        raise ValueError("need at least 3 numbers")
    arr = list(nums)
    n = len(arr)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    p1 = arr[-1] * arr[-2] * arr[-3]
    p2 = arr[0] * arr[1] * arr[-1]
    return p1 if p1 > p2 else p2


def parse_ints(text, separator=","):
    """Split by hand and convert to integers (raises ValueError on bad input)."""
    parts, current = [], ""
    for ch in text:
        if ch == separator:
            parts.append(current)
            current = ""
        else:
            current += ch
    parts.append(current)
    return [int(p.strip()) for p in parts]


def main():
    print("Max Product of Three (type q to quit)")
    while True:
        text = input("Numbers separated by commas: ")
        if text.strip().lower() == "q":
            break
        try:
            nums = parse_ints(text)
            print("Maximum product:", max_product_of_three(nums))
        except ValueError as err:
            print("Error:", err, "- enter at least 3 integers separated by commas.")


if __name__ == "__main__":
    main()

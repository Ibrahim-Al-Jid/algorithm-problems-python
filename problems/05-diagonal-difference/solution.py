"""Problem 5 - Diagonal Difference.

Return the absolute difference between the two diagonal sums of a square matrix
and whether that difference is zero.
"""


def diagonal_difference(matrix):
    """Return (difference, is_zero). O(n)."""
    n = len(matrix)
    for row in matrix:
        if len(row) != n:
            raise ValueError("matrix must be square")
    left_to_right = right_to_left = 0
    for i in range(n):
        left_to_right += matrix[i][i]
        right_to_left += matrix[i][n - i - 1]
    diff = left_to_right - right_to_left
    if diff < 0:
        diff = -diff
    return diff, diff == 0


def main():
    n = int(input("Size n of the square matrix: "))
    matrix = []
    for i in range(n):
        row = [int(x) for x in input("Row %d: " % (i + 1)).split()]
        if len(row) != n:
            raise SystemExit("Row %d must have %d numbers" % (i + 1, n))
        matrix.append(row)
    diff, is_zero = diagonal_difference(matrix)
    print(diff)
    print(str(is_zero).lower())


if __name__ == "__main__":
    main()

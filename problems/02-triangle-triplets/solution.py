"""Problem 2 - Triangle Triplets.

A triplet (P, Q, R), P < Q < R, is triangular when
  A[P] + A[Q] > A[R], A[Q] + A[R] > A[P] and A[R] + A[P] > A[Q].

This version counts all triangular triplets, supports an optional index range
[start, end] and can return the triplets themselves.
"""


def _window(A, start, end):
    n = len(A)
    if n == 0:
        return 0, -1
    if end is None or end >= n:
        end = n - 1
    if start < 0 or start > end:
        raise ValueError("invalid range: need 0 <= start <= end")
    return start, end


def count_triangular_triplets(A, start=0, end=None, return_triplets=False):
    """Count triangular triplets inside A[start..end] (inclusive indices).

    return_triplets=False -> returns the count (int).
    return_triplets=True  -> returns (count, [(a, b, c), ...]) with values taken
                             in index order P < Q < R.
    """
    start, end = _window(A, start, end)
    triplets = []
    count = 0
    for p in range(start, end - 1):
        for q in range(p + 1, end):
            for r in range(q + 1, end + 1):
                if A[p] + A[q] > A[r] and A[q] + A[r] > A[p] and A[r] + A[p] > A[q]:
                    count += 1
                    if return_triplets:
                        triplets.append((A[p], A[q], A[r]))
    return (count, triplets) if return_triplets else count


def has_triangular_triplet(A):
    """Original task: return 1 if some triangular triplet exists, else 0.

    Sort, then it is enough to test neighbours: O(n log n).
    """
    s = sorted(A)
    for i in range(len(s) - 2):
        if s[i] + s[i + 1] > s[i + 2]:
            return 1
    return 0


def count_triangular_triplets_fast(A, start=0, end=None):
    """Count-only version in O(n^2): sort the window, then two pointers.

    For sorted a <= b <= c, the single test a + b > c is enough (it also forces
    a > 0), so the other two inequalities are not checked.
    """
    start, end = _window(A, start, end)
    s = sorted(v for v in A[start:end + 1])
    total = 0
    n = len(s)
    for k in range(2, n):
        i, j = 0, k - 1
        while i < j:
            if s[i] + s[j] > s[k]:
                total += j - i
                j -= 1
            else:
                i += 1
    return total


def parse_ints(text):
    values = []
    for piece in text.replace(" ", "").split(","):
        if piece != "":
            values.append(int(piece))
    return values


def main():
    A = parse_ints(input("Array (comma separated): "))
    rng = input("Optional range 'start,end' (Enter for the whole array): ").strip()
    start, end = (0, None)
    if rng:
        s, e = parse_ints(rng)
        start, end = s, e
    print("Input:", A)
    print("Output:", count_triangular_triplets(A, start, end, return_triplets=True))


if __name__ == "__main__":
    main()

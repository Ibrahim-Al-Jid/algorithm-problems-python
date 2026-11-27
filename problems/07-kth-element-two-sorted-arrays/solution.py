"""Problem 7 - K-th Element of Two Sorted Arrays.

Return the element at position k (1-based) of the merged sorted array.
"""


def kth_by_merge(arr1, arr2, k):
    """Walk both arrays with two pointers until k elements are taken. O(k)."""
    _check(arr1, arr2, k)
    i = j = 0
    value = None
    for _ in range(k):
        if j >= len(arr2) or (i < len(arr1) and arr1[i] <= arr2[j]):
            value = arr1[i]
            i += 1
        else:
            value = arr2[j]
            j += 1
    return value


def kth_binary_search(arr1, arr2, k):
    """Binary search on how many elements come from the shorter array.
    O(log(min(m, k))) time, O(1) space."""
    _check(arr1, arr2, k)
    if len(arr1) > len(arr2):
        arr1, arr2 = arr2, arr1
    m, n = len(arr1), len(arr2)
    lo, hi = max(0, k - n), min(k, m)
    INF = float("inf")
    while lo <= hi:
        i = (lo + hi) // 2          # taken from arr1
        j = k - i                   # taken from arr2
        a_left = arr1[i - 1] if i > 0 else -INF
        a_right = arr1[i] if i < m else INF
        b_left = arr2[j - 1] if j > 0 else -INF
        b_right = arr2[j] if j < n else INF
        if a_left <= b_right and b_left <= a_right:
            return max(a_left, b_left)
        if a_left > b_right:
            hi = i - 1
        else:
            lo = i + 1
    raise ValueError("inputs are not sorted")


def merge_sorted(arr1, arr2):
    merged, i, j = [], 0, 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            merged.append(arr1[i]); i += 1
        else:
            merged.append(arr2[j]); j += 1
    merged.extend(arr1[i:])
    merged.extend(arr2[j:])
    return merged


def _check(arr1, arr2, k):
    if not 1 <= k <= len(arr1) + len(arr2):
        raise ValueError("k must be between 1 and %d" % (len(arr1) + len(arr2)))


def main():
    arr1 = [int(x) for x in input("First sorted array (space separated): ").split()]
    arr2 = [int(x) for x in input("Second sorted array (space separated): ").split()]
    k = int(input("k: "))
    print("Merged:", merge_sorted(arr1, arr2))
    print("The %d-th element is: %s" % (k, kth_binary_search(arr1, arr2, k)))


if __name__ == "__main__":
    main()

"""Problem 10 - Median of Two Sorted Arrays."""


def median_by_merge(nums1, nums2):
    """Merge, then take the middle. O(m + n) time, O(m + n) space."""
    if len(nums1) + len(nums2) == 0:
        raise ValueError("both arrays are empty")
    merged, i, j = [], 0, 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] <= nums2[j]:
            merged.append(nums1[i]); i += 1
        else:
            merged.append(nums2[j]); j += 1
    merged.extend(nums1[i:])
    merged.extend(nums2[j:])
    n = len(merged)
    if n % 2 == 1:
        return merged[n // 2]
    return (merged[n // 2 - 1] + merged[n // 2]) / 2


def median_binary_search(nums1, nums2):
    """Partition the shorter array. O(log(min(m, n))) time, O(1) space."""
    if len(nums1) + len(nums2) == 0:
        raise ValueError("both arrays are empty")
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    half = (m + n + 1) // 2
    INF = float("inf")
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = half - i
        a_left = nums1[i - 1] if i > 0 else -INF
        a_right = nums1[i] if i < m else INF
        b_left = nums2[j - 1] if j > 0 else -INF
        b_right = nums2[j] if j < n else INF
        if a_left <= b_right and b_left <= a_right:
            left_max = max(a_left, b_left)
            if (m + n) % 2 == 1:
                return left_max
            return (left_max + min(a_right, b_right)) / 2
        if a_left > b_right:
            hi = i - 1
        else:
            lo = i + 1
    raise ValueError("inputs are not sorted")


def main():
    nums1 = [int(x) for x in input("First sorted array (space separated, may be empty): ").split()]
    nums2 = [int(x) for x in input("Second sorted array (space separated, may be empty): ").split()]
    print("Median:", median_binary_search(nums1, nums2))


if __name__ == "__main__":
    main()

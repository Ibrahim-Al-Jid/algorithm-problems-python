"""Problem 6 - Wiggle Sort.

Reorder nums so that nums[0] < nums[1] > nums[2] < nums[3] ...

Sort, split into a smaller half and a larger half, and interleave them with
each half taken from its largest element downwards. Taking the halves in
reverse keeps equal values apart (the standard trick for duplicates).
The smaller half gets the extra element when n is odd (it fills the even slots).
"""


def wiggle_sort(nums):
    """Return a new list in wiggle order. O(n log n) time, O(n) space."""
    n = len(nums)
    s = sorted(nums)
    half = (n + 1) // 2
    small = s[:half][::-1]
    large = s[half:][::-1]
    result = [0] * n
    result[0::2] = small
    result[1::2] = large
    if not is_wiggle(result):
        raise ValueError("no valid wiggle ordering exists for this input")
    return result


def is_wiggle(arr):
    for i in range(1, len(arr)):
        if i % 2 == 1 and not arr[i - 1] < arr[i]:
            return False
        if i % 2 == 0 and not arr[i - 1] > arr[i]:
            return False
    return True


def main():
    nums = [int(x) for x in input("Array elements separated by commas: ").replace(" ", "").split(",") if x]
    print("Original array:", nums)
    print("Wiggle sorted:", wiggle_sort(nums))


if __name__ == "__main__":
    main()

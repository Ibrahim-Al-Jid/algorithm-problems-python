"""Problem 8 - Dominator.

The dominator of A is the value that occurs in more than half of the elements.
Return the index of any element holding it, or -1 if there is no dominator.

Boyer-Moore majority vote: one pass finds the only possible candidate, a second
pass confirms it. O(n) time, O(1) extra space (the old version was O(n^2)).
"""


def dominator_index(A):
    """Index of any dominator element, or -1."""
    candidate, votes = None, 0
    for v in A:
        if votes == 0:
            candidate, votes = v, 1
        elif v == candidate:
            votes += 1
        else:
            votes -= 1
    if candidate is None:
        return -1
    count, last = 0, -1
    for i, v in enumerate(A):
        if v == candidate:
            count += 1
            last = i
    return last if count * 2 > len(A) else -1


def dominator_indices(A):
    """All positions of the dominator value ([] when there is none)."""
    idx = dominator_index(A)
    if idx == -1:
        return []
    value = A[idx]
    return [i for i, v in enumerate(A) if v == value]


def dominator_bruteforce(A):
    """Reference O(n^2) version used by the tests."""
    n = len(A)
    for i in range(n):
        c = 0
        for j in range(n):
            if A[i] == A[j]:
                c += 1
        if c * 2 > n:
            return [j for j in range(n) if A[j] == A[i]]
    return []


def main():
    n = int(input("How many elements: "))
    A = [int(input("A[%d]: " % i)) for i in range(n)]
    indices = dominator_indices(A)
    if indices:
        print("Dominator value:", A[indices[0]])
        print("Positions:", indices)
        print("Index of one dominator element:", indices[0])
    else:
        print("No dominator found.")
        print(-1)


if __name__ == "__main__":
    main()

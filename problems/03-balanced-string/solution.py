"""Problem 3 - Balanced String.

A string is balanced when it has exactly two different characters and both
appear the same number of times. Return the length of the longest balanced
substring of S (0 if there is none).

Idea: for every pair of letters (a, b), look only at the stretches of S made of
a and b. Inside a stretch, walk with a running balance (+1 for a, -1 for b).
Two equal balances at positions i < j mean the substring between them has the
same number of a's and b's. Keep the first position of each balance in a dict.
Time O(k^2 * n) for k distinct letters (k <= 26 for lowercase text), space O(n).
"""


def longest_balanced_substring(S):
    """Return (length, substring). (0, "") when there is no balanced substring."""
    letters = []
    for ch in S:
        if ch not in letters:
            letters.append(ch)

    best_len, best_start = 0, 0
    for x in range(len(letters)):
        for y in range(x + 1, len(letters)):
            a, b = letters[x], letters[y]
            first = {0: 0}      # balance -> earliest index (prefix length)
            balance = 0
            for i, ch in enumerate(S + "\0"):          # sentinel closes the last stretch
                if ch != a and ch != b:
                    first = {0: i + 1}
                    balance = 0
                    continue
                balance += 1 if ch == a else -1
                pos = i + 1
                if balance in first:
                    length = pos - first[balance]
                    if length > best_len:
                        best_len, best_start = length, first[balance]
                else:
                    first[balance] = pos
    return best_len, S[best_start:best_start + best_len]


def is_balanced(sub):
    """Check the definition directly: exactly two letters, equal counts."""
    counts = {}
    for ch in sub:
        counts[ch] = counts.get(ch, 0) + 1
    if len(counts) != 2:
        return False
    v = list(counts.values())
    return v[0] == v[1]


def longest_balanced_bruteforce(S):
    """Reference O(n^3) version used by the tests."""
    best = 0
    for i in range(len(S)):
        for j in range(i + 1, len(S) + 1):
            if j - i > best and is_balanced(S[i:j]):
                best = j - i
    return best


def main():
    S = input("Enter a string: ")
    length, sub = longest_balanced_substring(S)
    print("Input String:", S)
    if length:
        print("Longest balanced substring: '%s'" % sub)
        print("Length:", length)
    else:
        print("No balanced substring found (length 0).")


if __name__ == "__main__":
    main()

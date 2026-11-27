# Algorithm Problems in Python

[English](README.md) | [العربية](README.ar.md)

Ten classic algorithm problems from a university course, each with a clean Python solution, a plain-language explanation, a complexity analysis and tests. Several problems come with both a simple version and an optimized one so you can compare them.

## Problems

| # | Problem | Complexity of the main solution |
|---|---------|------|
| 01 | [Max Product of Three](problems/01-max-product-of-three) | Time O(n), space O(1) |
| 02 | [Triangle Triplets](problems/02-triangle-triplets) | Listing O(n^3); count-only O(n^2); existence O(n log n) |
| 03 | [Balanced String](problems/03-balanced-string) | Time O(k^2 * n) for k distinct letters (at most 26 for lowercase), space O(n) |
| 04 | [Birthday Cake Candles](problems/04-birthday-cake-candles) | Time O(n), space O(n) |
| 05 | [Diagonal Difference](problems/05-diagonal-difference) | Time O(n), space O(1) after reading the matrix |
| 06 | [Wiggle Sort](problems/06-wiggle-sort) | Time O(n log n), space O(n) |
| 07 | [K-th Element of Two Sorted Arrays](problems/07-kth-element-two-sorted-arrays) | Merge O(k); binary search O(log(min(m, k))) |
| 08 | [Dominator](problems/08-dominator) | Time O(n), space O(1) extra (O(n) for the list of positions) |
| 09 | [Distinct Values in a Stream](problems/09-distinct-values-stream) | Time O(n); memory O(1) (fixed 2 MB bitmap) or O(k) for the set |
| 10 | [Median of Two Sorted Arrays](problems/10-median-two-sorted-arrays) | Merge O(m + n); binary search O(log(min(m, n))) |

The original task sheet is in [`docs/algorithms-tasks-2024.pdf`](docs/algorithms-tasks-2024.pdf).

## Quick start

Python 3.8+ only. No packages to install.

```bash
git clone https://github.com/Ibrahim-Al-Jid/algorithm-problems-python.git
cd algorithm-problems-python

# run one problem interactively
python problems/03-balanced-string/solution.py


# run all tests
python -m unittest discover -s tests -v
```

The last test run is saved in [`results/test_output.txt`](results/test_output.txt): 28 tests, all passing. Fast versions are checked against simple brute-force versions on random inputs.

## Structure

```
problems/NN-name/solution.py   solution with importable functions and a small command line
problems/NN-name/README.md     task, examples, approach and complexity (English + Arabic)
tests/test_solutions.py        unit tests for all ten problems
docs/                          the original task sheet (PDF)
results/test_output.txt        saved test run
```

## Notes

- Problem 1 avoids built-in sorting and max/min, as the task sheet asks.
- In problem 2 the PDF's second sample output contains a 16 that is not in the input array. The correct answer for `[10, 2, 5, 1, 8, 20]` is one triplet, `(10, 5, 8)`.

## License

MIT, see [LICENSE](LICENSE). History: [CHANGELOG.md](CHANGELOG.md).

# Changelog

[English](CHANGELOG.md) | [العربية](CHANGELOG.ar.md)

## 2026-11-27 - Full overhaul

**What was wrong**
- Problem 7 crashed on every run: `k` was never passed to the function.
- Problem 6 lost the last element for odd-length input (`[1, 2, 3]` gave `[1, 3]`).
- Problem 3 was O(n^3) although the task asks for an efficient algorithm, and it rejected valid strings such as `"ab"`.
- Problem 4 did not match the task sheet: `[4, 4, 1, 3]` printed an error message instead of max height, count and symmetry, and it never rearranged the candles.
- Problem 2 had no `[start, end]` range and no `return_triplets` flag, both required by the task sheet.
- Problem 8 compared every pair (O(n^2)); problem 1 looped forever, ran at import time and wrote `results.txt`.
- Scripts ran on import, so nothing could be reused or tested. There were no tests.
- Folder names had spaces and trailing blanks; READMEs had credit lines and placeholder sections.

**Fixed**
- All ten solutions rewritten as importable functions with a small command line behind `if __name__ == "__main__"`.
- Problems 3 and 8 are now efficient (O(k^2 n) and O(n)); problems 7 and 10 also have O(log) versions; problem 9 has a fixed-memory bitmap version.

**Added**
- 28 unit tests, including checks of fast versions against brute force on random inputs, and the saved run in `results/test_output.txt`.
- English and Arabic READMEs for the repo and for every problem.
- Note on the task sheet's wrong sample output for problem 2.
- Social preview image, repository description and topics.

**Removed**
- Author and collaboration credit lines, `results.txt` side effects, and the old per-problem file names.

**Renamed**
- Repository `Algorithmic-Problem-Solutions` to `algorithm-problems-python`; folders to `problems/NN-name/`; the PDF moved to `docs/algorithms-tasks-2024.pdf`.

## 2025-10-20 to 2025-10-23 - Original version

- Ten problems from the "Algorithms Practical Tasks 2024" sheet uploaded as Python scripts, each with a README (description, pseudo-code, complexity, sample run).
- A pull request fixed the Max Product of Three README and script.
- Root README with the problem list; MIT license; the task sheet PDF.

# 03. Balanced String

[English](#english) | [العربية](#العربية)

## English

**Task.** A string is balanced if it has exactly two different characters, each appearing the same number of times. Return the length of the longest balanced substring.

**Examples**
```
S = "cabbacc"  -> 4  ("abba")
S = "abababa"  -> 6
S = "aaaaaaa"  -> 0
```

**Approach.** For each pair of letters (a, b), scan the stretches made only of a and b with a running balance (+1 for a, -1 for b). Equal balances at two positions mean equal counts in between; a dict stores the first position of each balance.

**Complexity.** Time O(k^2 * n) for k distinct letters (at most 26 for lowercase), space O(n). The old version was O(n^3).

**Function.** `longest_balanced_substring(S)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** النص المتوازن هو اللي فيه حرفين مختلفين بالظبط وكل حرف بيتكرر نفس العدد من المرات. المطلوب طول أطول جزء متوازن.

**أمثلة**
```
S = "cabbacc"  -> 4  ("abba")
S = "abababa"  -> 6
S = "aaaaaaa"  -> 0
```

**الفكرة.** لكل زوج حروف (a, b) بنمشي على الأجزاء اللي فيها الحرفين دول بس وبنحسب رصيد (+1 للـ a و -1 للـ b). لو الرصيد اتكرر في مكانين يبقى اللي بينهم متساوي. بنخزن أول مكان لكل رصيد في dict.

**التعقيد.** Time O(k^2 * n) for k distinct letters (at most 26 for lowercase), space O(n). The old version was O(n^3).

**الدالة.** `longest_balanced_substring(S)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

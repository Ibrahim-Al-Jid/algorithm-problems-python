# 08. Dominator

[English](#english) | [العربية](#العربية)

## English

**Task.** The dominator is the value that occurs in more than half of the elements. Return the position(s) where it occurs, or -1 if there is none.

**Examples**
```
A = [3, 4, 3, 2, 3, -1, 3, 3]
Dominator: 3, positions [0, 2, 4, 6, 7]
```

**Approach.** Boyer-Moore majority vote: one pass finds the only possible candidate and a second pass confirms it. The old version compared every pair (O(n^2)).

**Complexity.** Time O(n), space O(1) extra (O(n) for the list of positions).

**Function.** `dominator_indices(A) / dominator_index(A)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** المسيطر هو القيمة اللي بتتكرر في أكتر من نص العناصر. رجّع مواضعها أو -1 لو مفيش.

**أمثلة**
```
A = [3, 4, 3, 2, 3, -1, 3, 3]
Dominator: 3, positions [0, 2, 4, 6, 7]
```

**الفكرة.** خوارزمية Boyer-Moore: مرور أول بيطلّع المرشح الوحيد الممكن ومرور تاني بيأكده. النسخة القديمة كانت بتقارن كل زوج (O(n^2)).

**التعقيد.** Time O(n), space O(1) extra (O(n) for the list of positions).

**الدالة.** `dominator_indices(A) / dominator_index(A)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

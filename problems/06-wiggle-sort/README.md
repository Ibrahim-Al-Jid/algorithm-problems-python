# 06. Wiggle Sort

[English](#english) | [العربية](#العربية)

## English

**Task.** Reorder an array so that nums[0] < nums[1] > nums[2] < nums[3] ...

**Examples**
```
Input:  [1, 5, 1, 1, 6, 4]
Output: [1, 6, 1, 5, 1, 4]
```

**Approach.** Sort, split into a smaller half (it gets the extra element when n is odd) and a larger half, reverse each, and interleave. Reversing keeps equal values apart. The old version lost the last element for odd lengths.

**Complexity.** Time O(n log n), space O(n). The result is checked with `is_wiggle`.

**Function.** `wiggle_sort(nums)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** رتّب المصفوفة بحيث nums[0] < nums[1] > nums[2] < nums[3] ...

**أمثلة**
```
Input:  [1, 5, 1, 1, 6, 4]
Output: [1, 6, 1, 5, 1, 4]
```

**الفكرة.** بنرتب ونقسم لنص أصغر (ياخد العنصر الزيادة لو العدد فردي) ونص أكبر، بنعكس كل نص وندمجهم بالتبادل. العكس بيفصل القيم المتساوية. النسخة القديمة كانت بتضيّع آخر عنصر في الأطوال الفردية.

**التعقيد.** Time O(n log n), space O(n). The result is checked with `is_wiggle`.

**الدالة.** `wiggle_sort(nums)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

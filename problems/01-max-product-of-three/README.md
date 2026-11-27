# 01. Max Product of Three

[English](#english) | [العربية](#العربية)

## English

**Task.** Given an array of at least 3 integers, return the largest product of any three of them.

**Examples**
```
Input:  [1, 2, 3, 4]
Output: 24

Input:  [-3, 1, 2, -2, 5, 6]
Output: 60
```

**Approach.** The answer is either (three largest) or (two smallest, which may both be negative, times the largest). One pass keeps the 3 largest and 2 smallest values, so no sorting is needed.

**Complexity.** Time O(n), space O(1). `max_product_of_three_sorted` (bubble sort, O(n^2)) is kept as a reference.

**Function.** `max_product_of_three(nums)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** عندك مصفوفة فيها 3 أعداد صحيحة على الأقل، المطلوب أكبر حاصل ضرب ممكن لأي 3 عناصر منها.

**أمثلة**
```
Input:  [1, 2, 3, 4]
Output: 24

Input:  [-3, 1, 2, -2, 5, 6]
Output: 60
```

**الفكرة.** الإجابة يا إما أكبر 3 أرقام، يا إما أصغر رقمين (ممكن يكونوا سالبين) في أكبر رقم. بمرور واحد على المصفوفة بنحتفظ بأكبر 3 وأصغر 2 من غير ترتيب.

**التعقيد.** Time O(n), space O(1). `max_product_of_three_sorted` (bubble sort, O(n^2)) is kept as a reference.

**الدالة.** `max_product_of_three(nums)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

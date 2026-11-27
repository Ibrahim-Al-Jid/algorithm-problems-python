# 07. K-th Element of Two Sorted Arrays

[English](#english) | [العربية](#العربية)

## English

**Task.** Given two sorted arrays, return the element at position k (1-based) of the merged sorted array.

**Examples**
```
Array 1 = [2, 3, 6, 7, 9], Array 2 = [1, 4, 8, 10], k = 5  ->  6
Array 1 = [100, 112, 256, 349, 770], Array 2 = [72, 86, 113, 119, 265, 445, 892], k = 7  ->  256
```

**Approach.** `kth_by_merge` walks two pointers k steps. `kth_binary_search` binary-searches how many of the k elements come from the shorter array. The old script crashed because it never passed k to its function.

**Complexity.** Merge O(k); binary search O(log(min(m, k))).

**Function.** `kth_binary_search(arr1, arr2, k)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** عندك مصفوفتين مرتبتين، رجّع العنصر رقم k (من 1) في المصفوفة المدموجة المرتبة.

**أمثلة**
```
Array 1 = [2, 3, 6, 7, 9], Array 2 = [1, 4, 8, 10], k = 5  ->  6
Array 1 = [100, 112, 256, 349, 770], Array 2 = [72, 86, 113, 119, 265, 445, 892], k = 7  ->  256
```

**الفكرة.** `kth_by_merge` بيمشي بمؤشرين k خطوة. `kth_binary_search` بيعمل بحث ثنائي على عدد العناصر اللي جاية من المصفوفة الأقصر. السكريبت القديم كان بيقع لأنه ما بيبعتش k للدالة.

**التعقيد.** Merge O(k); binary search O(log(min(m, k))).

**الدالة.** `kth_binary_search(arr1, arr2, k)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

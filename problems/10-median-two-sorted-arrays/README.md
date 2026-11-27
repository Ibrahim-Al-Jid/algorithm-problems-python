# 10. Median of Two Sorted Arrays

[English](#english) | [العربية](#العربية)

## English

**Task.** Return the median of two sorted arrays (m + n >= 1).

**Examples**
```
nums1 = [1, 3], nums2 = [2]      ->  2
nums1 = [1, 2], nums2 = [3, 4]      ->  2.5
```

**Approach.** `median_by_merge` merges and takes the middle. `median_binary_search` partitions the shorter array so that the left halves hold the smaller values. Empty arrays are handled.

**Complexity.** Merge O(m + n); binary search O(log(min(m, n))).

**Function.** `median_binary_search(nums1, nums2)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** رجّع وسيط مصفوفتين مرتبتين (m + n على الأقل 1).

**أمثلة**
```
nums1 = [1, 3], nums2 = [2]      ->  2
nums1 = [1, 2], nums2 = [3, 4]      ->  2.5
```

**الفكرة.** `median_by_merge` بتدمج وتاخد النص. `median_binary_search` بتقسم المصفوفة الأقصر بحيث الأنصاف الشمال فيها القيم الأصغر. المصفوفات الفاضية متغطية.

**التعقيد.** Merge O(m + n); binary search O(log(min(m, n))).

**الدالة.** `median_binary_search(nums1, nums2)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

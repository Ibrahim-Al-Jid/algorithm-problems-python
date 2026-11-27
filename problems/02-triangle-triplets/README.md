# 02. Triangle Triplets

[English](#english) | [العربية](#العربية)

## English

**Task.** Count the triplets (P < Q < R) whose values can be the sides of a triangle (each pair sums to more than the third). Optionally search only a range [start, end] and optionally return the triplets.

**Examples**
```
Input:  [10, 50, 1]
Output: (0, [])

Input:  [10, 2, 5, 1, 8, 20]
Output: (1, [(10, 5, 8)])
```

**Approach.** Brute force over index triples for listing (O(n^3)). For counting only, sort and use two pointers (O(n^2)). `has_triangular_triplet` answers the original 1/0 question in O(n log n) by checking neighbours in sorted order. Note: the PDF's second example output lists triplets with a 16, which is not in the array; the only valid triplet is (10, 5, 8).

**Complexity.** Listing O(n^3); count-only O(n^2); existence O(n log n).

**Function.** `count_triangular_triplets(A, start=0, end=None, return_triplets=False)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** عد الثلاثيات (P < Q < R) اللي قيمها تصلح أضلاع مثلث (مجموع أي ضلعين أكبر من الثالث). ينفع تحدد مدى [start, end] وتطلب الثلاثيات نفسها.

**أمثلة**
```
Input:  [10, 50, 1]
Output: (0, [])

Input:  [10, 2, 5, 1, 8, 20]
Output: (1, [(10, 5, 8)])
```

**الفكرة.** للعرض بنجرب كل الثلاثيات (O(n^3)). للعد بس بنرتب ونستخدم مؤشرين (O(n^2)). والدالة `has_triangular_triplet` بتجاوب سؤال 1/0 الأصلي في O(n log n). ملاحظة: مثال الـ PDF التاني فيه ناتج فيه رقم 16 مش موجود في المصفوفة، والثلاثي الوحيد الصحيح هو (10, 5, 8).

**التعقيد.** Listing O(n^3); count-only O(n^2); existence O(n log n).

**الدالة.** `count_triangular_triplets(A, start=0, end=None, return_triplets=False)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

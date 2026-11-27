# 05. Diagonal Difference

[English](#english) | [العربية](#العربية)

## English

**Task.** For a square matrix, return the absolute difference between the two diagonal sums and whether that difference is zero.

**Examples**
```
3
11 2 4
4 5 6
10 8 -12

Output: 15
        false
```

**Approach.** Sum matrix[i][i] and matrix[i][n-1-i] in one loop and take the absolute value.

**Complexity.** Time O(n), space O(1) after reading the matrix.

**Function.** `diagonal_difference(matrix)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** لمصفوفة مربعة، رجّع الفرق المطلق بين مجموع القطرين وهل الفرق صفر.

**أمثلة**
```
3
11 2 4
4 5 6
10 8 -12

Output: 15
        false
```

**الفكرة.** بنجمع matrix[i][i] و matrix[i][n-1-i] في لوب واحد ونخد القيمة المطلقة.

**التعقيد.** Time O(n), space O(1) after reading the matrix.

**الدالة.** `diagonal_difference(matrix)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

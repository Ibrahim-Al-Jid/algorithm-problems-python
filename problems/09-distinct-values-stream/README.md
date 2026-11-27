# 09. Distinct Values in a Stream

[English](#english) | [العربية](#العربية)

## English

**Task.** Count the distinct values of a stream read one element at a time, without storing the whole array. Values are in [-1,000,000, 1,000,000].

**Examples**
```
A = [2, 1, 1, 2, 3, 1]  ->  3
```

**Approach.** `count_distinct_stream` uses a 2,000,001-byte bitmap, so memory stays fixed however long the stream is. `count_distinct_stream_set` uses a set whose size grows with the distinct values.

**Complexity.** Time O(n); memory O(1) (fixed 2 MB bitmap) or O(k) for the set.

**Function.** `count_distinct_stream(stream)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** عد القيم المختلفة في stream بتتقرا عنصر عنصر من غير ما تخزن المصفوفة كلها. القيم بين -1,000,000 و 1,000,000.

**أمثلة**
```
A = [2, 1, 1, 2, 3, 1]  ->  3
```

**الفكرة.** `count_distinct_stream` بتستخدم bitmap حجمه 2,000,001 بايت فالذاكرة ثابتة مهما طال الـ stream. `count_distinct_stream_set` بتستخدم set بيكبر مع عدد القيم المختلفة.

**التعقيد.** Time O(n); memory O(1) (fixed 2 MB bitmap) or O(k) for the set.

**الدالة.** `count_distinct_stream(stream)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

# 04. Birthday Cake Candles

[English](#english) | [العربية](#العربية)

## English

**Task.** Return the tallest candle height, how many candles have it, and whether the tallest candles are placed symmetrically around the centre. If not, rearrange the candles so they are.

**Examples**
```
Input:  4 4 1 3
Max height: 4
Number of tallest candles: 2
Is symmetric: False
Symmetric arrangement: [4, 1, 3, 4]
```

**Approach.** One pass finds the maximum and its count. Symmetric means position i is tallest exactly when position n-1-i is. `make_symmetric` puts the tallest candles on mirrored positions (and one in the middle if the count is odd); it returns None when that is impossible, e.g. [5, 1].

**Complexity.** Time O(n), space O(n).

**Function.** `birthday_cake_candles(candles)` in [`solution.py`](solution.py)

**Run**
```bash
python solution.py
```

## العربية

**المطلوب.** رجّع أطول شمعة وعددها وهل الشموع الأطول متماثلة حوالين المنتصف. لو مش متماثلة رتّبهم بحيث يبقوا متماثلين.

**أمثلة**
```
Input:  4 4 1 3
Max height: 4
Number of tallest candles: 2
Is symmetric: False
Symmetric arrangement: [4, 1, 3, 4]
```

**الفكرة.** بمرور واحد بنجيب أطول شمعة وعددها. متماثل معناها إن الموضع i أطول لو وبس لو الموضع n-1-i أطول. الدالة `make_symmetric` بتحط الأطول في مواضع متقابلة (وواحدة في النص لو العدد فردي) وبترجع None لو مستحيل زي [5, 1].

**التعقيد.** Time O(n), space O(n).

**الدالة.** `birthday_cake_candles(candles)` في [`solution.py`](solution.py)

**التشغيل**
```bash
python solution.py
```

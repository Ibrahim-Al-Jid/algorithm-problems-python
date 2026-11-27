# حلول مسائل الخوارزميات بلغة Python

[English](README.md) | [العربية](README.ar.md)

عشر مسائل خوارزميات كلاسيكية من مادة جامعية، لكل مسألة حل نضيف بـ Python وشرح بسيط وتحليل للتعقيد واختبارات. في أكتر من مسألة فيه نسخة بسيطة ونسخة محسّنة عشان تقارن بينهم.

## المسائل

| # | المسألة | الاسم بالإنجليزي |
|---|---------|------|
| 01 | [أكبر حاصل ضرب لثلاثة أعداد](problems/01-max-product-of-three) | Max Product of Three |
| 02 | [ثلاثيات المثلث](problems/02-triangle-triplets) | Triangle Triplets |
| 03 | [النص المتوازن](problems/03-balanced-string) | Balanced String |
| 04 | [شموع التورتة](problems/04-birthday-cake-candles) | Birthday Cake Candles |
| 05 | [فرق القطرين](problems/05-diagonal-difference) | Diagonal Difference |
| 06 | [الترتيب المتعرّج](problems/06-wiggle-sort) | Wiggle Sort |
| 07 | [العنصر رقم k في مصفوفتين مرتبتين](problems/07-kth-element-two-sorted-arrays) | K-th Element of Two Sorted Arrays |
| 08 | [العنصر المسيطر](problems/08-dominator) | Dominator |
| 09 | [عدد القيم المختلفة في Stream](problems/09-distinct-values-stream) | Distinct Values in a Stream |
| 10 | [وسيط مصفوفتين مرتبتين](problems/10-median-two-sorted-arrays) | Median of Two Sorted Arrays |

ورقة المطلوب الأصلية موجودة في [`docs/algorithms-tasks-2024.pdf`](docs/algorithms-tasks-2024.pdf).

## التشغيل السريع

محتاج Python 3.8 أو أحدث فقط، ومفيش مكتبات تتثبت.

```bash
git clone https://github.com/Ibrahim-Al-Jid/algorithm-problems-python.git
cd algorithm-problems-python

# شغّل مسألة بشكل تفاعلي
python problems/03-balanced-string/solution.py

# شغّل كل الاختبارات
python -m unittest discover -s tests -v
```

آخر تشغيل للاختبارات متسجل في [`results/test_output.txt`](results/test_output.txt): 28 اختبار ونجحوا كلهم. النسخ السريعة بتتقارن بنسخ بسيطة (brute force) على مدخلات عشوائية.

## هيكل المشروع

```
problems/NN-name/solution.py   الحل (دوال تتستورد + واجهة سطر أوامر صغيرة)
problems/NN-name/README.md     المطلوب والأمثلة والفكرة والتعقيد (إنجليزي + عربي)
tests/test_solutions.py        اختبارات للمسائل العشرة
docs/                          ورقة المطلوب الأصلية (PDF)
results/test_output.txt        نتيجة تشغيل الاختبارات
```

## ملاحظات

- المسألة 1 بتتجنب الـ sort والـ max/min الجاهزين زي ما ورقة المطلوب طلبت.
- في المسألة 2 مثال الناتج التاني في الـ PDF فيه رقم 16 مش موجود في المصفوفة. الإجابة الصح للمصفوفة `[10, 2, 5, 1, 8, 20]` ثلاثي واحد بس: `(10, 5, 8)`.

## الترخيص

MIT، شوف [LICENSE](LICENSE). السجل: [CHANGELOG.ar.md](CHANGELOG.ar.md).

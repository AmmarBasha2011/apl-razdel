# مكتبة razdel للغة APL

مكتبة razdel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `razdel`.

## التثبيت

```
عمار مكتبة تحميل razdel
```

أو من داخل مشروعك:

```apl
استورد razdel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `razdel`، فلازم تكون متسطبة:

```
pip install razdel
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 16، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رازديل_رول_رول` | `razdel.rule.Rule` | دالة |
| `رازديل_رول_فونكتيون_رول` | `razdel.rule.FunctionRule` | دالة |
| `رازديل_ريكورد_ريكورد` | `razdel.record.Record` | دالة |
| `رازديل_ريكورد_مخزّن_بروبيرتي` | `razdel.record.cached_property` | دالة |
| `رازديل_سوبسترينج_جد_سوبسترينجس` | `razdel.substring.find_substrings` | دالة |
| `رازديل_سوبسترينج_سوبسترينج` | `razdel.substring.Substring` | دالة |
| `رازديل_سيجمينتيرس_أساس_ديبوج_سيجمينتير` | `razdel.segmenters.base.DebugSegmenter` | دالة |
| `رازديل_سيجمينتيرس_أساس_ديبوج_سيجمينتير_اربط` | `razdel.segmenters.base.DebugSegmenter.join` | دالة |
| `رازديل_سيجمينتيرس_أساس_ساف_التالي` | `razdel.segmenters.base.safe_next` | دالة |
| `رازديل_سيجمينتيرس_أساس_سيجمينتير` | `razdel.segmenters.base.Segmenter` | دالة |
| `رازديل_سيجمينتيرس_أساس_سيجمينتير_اربط` | `razdel.segmenters.base.Segmenter.join` | دالة |
| `رازديل_سيجمينتيرس_أساس_سيجمينتير_سيجمينت` | `razdel.segmenters.base.Segmenter.segment` | دالة |
| `رازديل_سيجمينتيرس_سوكر_بارس_زوج_سوكرس` | `razdel.segmenters.sokr.parse_pair_sokrs` | دالة |
| `رازديل_سيجمينتيرس_سوكر_بارس_سوكرس` | `razdel.segmenters.sokr.parse_sokrs` | دالة |
| `رازديل_قسّم_سبليتير` | `razdel.split.Splitter` | دالة |
| `رازديل_قسّم_قسّم` | `razdel.split.Split` | دالة |
| `رازديل_رول_JOIN` | `razdel.rule.JOIN` | ثابت |
| `رازديل_رول_SPLIT` | `razdel.rule.SPLIT` | ثابت |
| `رازديل_سيجمينتيرس_أساس_JOIN` | `razdel.segmenters.base.JOIN` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_CLOSE_براكيتس` | `razdel.segmenters.punct.CLOSE_BRACKETS` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_CLOSE_كوتيس` | `razdel.segmenters.punct.CLOSE_QUOTES` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_OPEN_براكيتس` | `razdel.segmenters.punct.OPEN_BRACKETS` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_OPEN_كوتيس` | `razdel.segmenters.punct.OPEN_QUOTES` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_باوندس` | `razdel.segmenters.punct.BOUNDS` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_براكيتس` | `razdel.segmenters.punct.BRACKETS` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_جينيريك_كوتيس` | `razdel.segmenters.punct.GENERIC_QUOTES` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_داشيس` | `razdel.segmenters.punct.DASHES` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_سميليس` | `razdel.segmenters.punct.SMILES` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_كوتيس` | `razdel.segmenters.punct.QUOTES` | ثابت |
| `رازديل_سيجمينتيرس_بونكت_يندينجس` | `razdel.segmenters.punct.ENDINGS` | ثابت |

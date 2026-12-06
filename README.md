# مكتبة baycomp للغة APL

مكتبة baycomp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `baycomp`.

## التثبيت

```
عمار مكتبة تحميل baycomp
```

أو من داخل مشروعك:

```apl
استورد baycomp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `baycomp`، فلازم تكون متسطبة:

```
pip install baycomp
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 30، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيكومب_سينجل_بوستيريور` | `baycomp.single.Posterior` | دالة |
| `بيكومب_سينجل_بوستيريور_بروبس` | `baycomp.single.Posterior.probs` | دالة |
| `بيكومب_سينجل_بوستيريور_بلوت` | `baycomp.single.Posterior.plot` | دالة |
| `بيكومب_سينجل_تو_عند_سينجل` | `baycomp.single.two_on_single` | دالة |
| `بيكومب_سينجل_كوريلاتيد_T_تيست` | `baycomp.single.CorrelatedTTest` | دالة |
| `بيكومب_سينجل_كوريلاتيد_T_تيست_بروبس` | `baycomp.single.CorrelatedTTest.probs` | دالة |
| `بيكومب_سينجل_كوريلاتيد_T_تيست_بلوت` | `baycomp.single.CorrelatedTTest.plot` | دالة |
| `بيكومب_سينجل_كوريلاتيد_T_تيست_عينة` | `baycomp.single.CorrelatedTTest.sample` | دالة |
| `بيكومب_سينجل_كوريلاتيد_T_تيست_كومبوت_إحصاءات` | `baycomp.single.CorrelatedTTest.compute_statistics` | دالة |
| `بيكومب_مولتيبل_بوستيريور` | `baycomp.multiple.Posterior` | دالة |
| `بيكومب_مولتيبل_بوستيريور_بروبس` | `baycomp.multiple.Posterior.probs` | دالة |
| `بيكومب_مولتيبل_بوستيريور_بلوت` | `baycomp.multiple.Posterior.plot` | دالة |
| `بيكومب_مولتيبل_بوستيريور_بلوت_سيمبليكس` | `baycomp.multiple.Posterior.plot_simplex` | دالة |
| `بيكومب_مولتيبل_بوستيريور_بلوت_هيستوجرام` | `baycomp.multiple.Posterior.plot_histogram` | دالة |
| `بيكومب_مولتيبل_تو_عند_مولتيبل` | `baycomp.multiple.two_on_multiple` | دالة |
| `بيكومب_مولتيبل_تيست` | `baycomp.multiple.Test` | دالة |
| `بيكومب_مولتيبل_تيست_بروبس` | `baycomp.multiple.Test.probs` | دالة |
| `بيكومب_مولتيبل_تيست_بلوت` | `baycomp.multiple.Test.plot` | دالة |
| `بيكومب_مولتيبل_تيست_بلوت_سيمبليكس` | `baycomp.multiple.Test.plot_simplex` | دالة |
| `بيكومب_مولتيبل_تيست_بلوت_هيستوجرام` | `baycomp.multiple.Test.plot_histogram` | دالة |
| `بيكومب_مولتيبل_تيست_عينة` | `baycomp.multiple.Test.sample` | دالة |
| `بيكومب_مولتيبل_سيجن_تيست` | `baycomp.multiple.SignTest` | دالة |
| `بيكومب_مولتيبل_سيجن_تيست_عينة` | `baycomp.multiple.SignTest.sample` | دالة |
| `بيكومب_مولتيبل_سيجنيد_رانك_تيست` | `baycomp.multiple.SignedRankTest` | دالة |
| `بيكومب_مولتيبل_سيجنيد_رانك_تيست_عينة` | `baycomp.multiple.SignedRankTest.sample` | دالة |
| `بيكومب_مولتيبل_هيرارتشيكال_تيست` | `baycomp.multiple.HierarchicalTest` | دالة |
| `بيكومب_مولتيبل_هيرارتشيكال_تيست_عينة` | `baycomp.multiple.HierarchicalTest.sample` | دالة |
| `بيكومب_وتيلس_استدعاء_شورتكوت` | `baycomp.utils.call_shortcut` | دالة |
| `بيكومب_وتيلس_تشيك_ارجس` | `baycomp.utils.check_args` | دالة |
| `بيكومب_وتيلس_سيبورن_بلت` | `baycomp.utils.seaborn_plt` | دالة |
| `بيكومب_مولتيبل_تيست_LEFT` | `baycomp.multiple.Test.LEFT` | ثابت |
| `بيكومب_مولتيبل_تيست_RIGHT` | `baycomp.multiple.Test.RIGHT` | ثابت |
| `بيكومب_مولتيبل_تيست_ROPE` | `baycomp.multiple.Test.ROPE` | ثابت |

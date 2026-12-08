# مكتبة graphot للغة APL

مكتبة graphot للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `graphot`.

## التثبيت

```
عمار مكتبة تحميل graphot
```

أو من داخل مشروعك:

```apl
استورد graphot
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `graphot`، فلازم تكون متسطبة:

```
pip install graphot
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 26، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جرافوت_أنواع_OT_إعداد` | `graphot.types.OTConfig` | دالة |
| `جرافوت_أنواع_OT_بروبليم` | `graphot.types.OTProblem` | دالة |
| `جرافوت_أنواع_OT_حالة` | `graphot.types.OTState` | دالة |
| `جرافوت_أنواع_OT_حالة_بريمال_نورم` | `graphot.types.OTState.primal_norm` | دالة |
| `جرافوت_أنواع_OT_ديبوج_تراك` | `graphot.types.OTDebugTrace` | دالة |
| `جرافوت_أنواع_OT_سولوتيون` | `graphot.types.OTSolution` | دالة |
| `جرافوت_أنواع_جراف_سبيك` | `graphot.types.GraphSpec` | دالة |
| `جرافوت_أنواع_جراف_سبيك_فروم_ديريكتيد_راتيس` | `graphot.types.GraphSpec.from_directed_rates` | دالة |
| `جرافوت_أنواع_جراف_سبيك_فروم_ونديريكتيد_ويغتس` | `graphot.types.GraphSpec.from_undirected_weights` | دالة |
| `جرافوت_أنواع_وقت_ديسكريتيزاتيون` | `graphot.types.TimeDiscretization` | دالة |
| `جرافوت_جراف_بويلد_جراف_فروم_ديريكتيد_راتيس` | `graphot.graph.build_graph_from_directed_rates` | دالة |
| `جرافوت_جراف_بويلد_جراف_فروم_ونديريكتيد_ويغتس` | `graphot.graph.build_graph_from_undirected_weights` | دالة |
| `جرافوت_سولفير_سولف_وت` | `graphot.solver.solve_ot` | دالة |
| `جرافوت_سولفير_كومبوت_اكتيون` | `graphot.solver.compute_action` | دالة |
| `جرافوت_مينس_سجل_متوسط_وبس` | `graphot.means.LogMeanOps` | دالة |
| `جرافوت_مينس_سجل_متوسط_وبس_بروجيكت_ك_توب` | `graphot.means.LogMeanOps.project_k_top` | دالة |
| `جرافوت_مينس_سجل_متوسط_وبس_ثيتا` | `graphot.means.LogMeanOps.theta` | دالة |
| `جرافوت_مينس_سجل_متوسط_وبس_دثيتا_دت` | `graphot.means.LogMeanOps.dtheta_dt` | دالة |
| `جرافوت_مينس_سجل_متوسط_وبس_دثيتا_دس` | `graphot.means.LogMeanOps.dtheta_ds` | دالة |
| `جرافوت_مينس_سجل_متوسط_وبس_وريجين_سوبيرجراد_يحتوي` | `graphot.means.LogMeanOps.origin_supergrad_contains` | دالة |
| `جرافوت_مينس_متوسط_وبس` | `graphot.means.MeanOps` | دالة |
| `جرافوت_مينس_متوسط_وبس_بروجيكت_ك_توب` | `graphot.means.MeanOps.project_k_top` | دالة |
| `جرافوت_مينس_متوسط_وبس_ثيتا` | `graphot.means.MeanOps.theta` | دالة |
| `جرافوت_مينس_متوسط_وبس_دثيتا_دت` | `graphot.means.MeanOps.dtheta_dt` | دالة |
| `جرافوت_مينس_متوسط_وبس_دثيتا_دس` | `graphot.means.MeanOps.dtheta_ds` | دالة |
| `جرافوت_مينس_متوسط_وبس_وريجين_سوبيرجراد_يحتوي` | `graphot.means.MeanOps.origin_supergrad_contains` | دالة |
| `جرافوت_أنواع_TYPE_تشيكينج` | `graphot.types.TYPE_CHECKING` | ثابت |

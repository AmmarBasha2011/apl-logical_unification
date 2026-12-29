Last updated: 2026-12-04

# مكتبة logical_unification للغة APL

مكتبة unification للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `unification`.

## التثبيت

```
عمار مكتبة تحميل logical_unification
```

أو من داخل مشروعك:

```apl
استورد unification
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `unification`، فلازم تكون متسطبة:

```
pip install logical-unification
```

## الكلمات اللي بتضيفها

**24 عنصراً عربياً** (الدوال: 24، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيفيكاتيون_طابق_ديسباتشير` | `unification.match.Dispatcher` | دالة |
| `ونيفيكاتيون_طابق_ديسباتشير_أضف` | `unification.match.Dispatcher.add` | دالة |
| `ونيفيكاتيون_طابق_ديسباتشير_ريجيستير` | `unification.match.Dispatcher.register` | دالة |
| `ونيفيكاتيون_طابق_ديسباتشير_ريسولف` | `unification.match.Dispatcher.resolve` | دالة |
| `ونيفيكاتيون_طابق_سوبيرسيديس` | `unification.match.supercedes` | دالة |
| `ونيفيكاتيون_طابق_طابق` | `unification.match.match` | دالة |
| `ونيفيكاتيون_طابق_فار_ديسباتشير` | `unification.match.VarDispatcher` | دالة |
| `ونيفيكاتيون_طابق_ورديرينج` | `unification.match.ordering` | دالة |
| `ونيفيكاتيون_طابق_يدج` | `unification.match.edge` | دالة |
| `ونيفيكاتيون_فاريابل_L_فار_نوع` | `unification.variable.LVarType` | دالة |
| `ونيفيكاتيون_فاريابل_فار` | `unification.variable.Var` | دالة |
| `ونيفيكاتيون_فاريابل_فارس` | `unification.variable.vars` | دالة |
| `ونيفيكاتيون_فاريابل_فاريابليس` | `unification.variable.variables` | دالة |
| `ونيفيكاتيون_فاريابل_يسفار` | `unification.variable.isvar` | دالة |
| `ونيفيكاتيون_كور_تدفق_يفال` | `unification.core.stream_eval` | دالة |
| `ونيفيكاتيون_كور_ديبوج_ونيفي` | `unification.core.debug_unify` | دالة |
| `ونيفيكاتيون_كور_ونجراوند_L_فار_استثناء` | `unification.core.UngroundLVarException` | دالة |
| `ونيفيكاتيون_كور_ونجراوند_لفارس` | `unification.core.unground_lvars` | دالة |
| `ونيفيكاتيون_كور_ونيفي_نو_طبّق` | `unification.core.unify_NoMap` | دالة |
| `ونيفيكاتيون_كور_يسجراوند` | `unification.core.isground` | دالة |
| `ونيفيكاتيون_مور_ونيفيابل` | `unification.more.unifiable` | دالة |
| `ونيفيكاتيون_وتيلس_اعكس_قاموس` | `unification.utils.reverse_dict` | دالة |
| `ونيفيكاتيون_وتيلس_ترانسيتيف_جلب` | `unification.utils.transitive_get` | دالة |
| `ونيفيكاتيون_وتيلس_فريز` | `unification.utils.freeze` | دالة |

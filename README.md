# مكتبة varname للغة APL

مكتبة varname للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `varname`.

## التثبيت

```
عمار مكتبة تحميل varname
```

أو من داخل مشروعك:

```apl
استورد varname
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `varname`، فلازم تكون متسطبة:

```
pip install varname
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 55، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فارنام_كور_ارجنام` | `varname.core.argname` | دالة |
| `فارنام_كور_فارنام` | `varname.core.varname` | دالة |
| `فارنام_كور_ناميوف` | `varname.core.nameof` | دالة |
| `فارنام_كور_ويل` | `varname.core.will` | دالة |
| `فارنام_هيلبيرس_جسوبج` | `varname.helpers.jsobj` | دالة |
| `فارنام_هيلبيرس_ديبوج` | `varname.helpers.debug` | دالة |
| `فارنام_هيلبيرس_ريجيستير` | `varname.helpers.register` | دالة |
| `فارنام_هيلبيرس_غلاف` | `varname.helpers.Wrapper` | دالة |
| `فارنام_هيلبيرس_يكسيك_كود` | `varname.helpers.exec_code` | دالة |
| `فارنام_وتيلس_إعداد` | `varname.utils.config` | دالة |
| `فارنام_وتيلس_اتاتش_يجنور_يد_إلى_مودول` | `varname.utils.attach_ignore_id_to_module` | دالة |
| `فارنام_وتيلس_ارجنود_ساورك` | `varname.utils.argnode_source` | دالة |
| `فارنام_وتيلس_جلب_ارجومينت_ساورسيس` | `varname.utils.get_argument_sources` | دالة |
| `فارنام_وتيلس_جلب_فونكتيون_كاليد_ارجنام` | `varname.utils.get_function_called_argname` | دالة |
| `فارنام_وتيلس_جلب_نود` | `varname.utils.get_node` | دالة |
| `فارنام_وتيلس_جلب_نود_حسب_فرام` | `varname.utils.get_node_by_frame` | دالة |
| `فارنام_وتيلس_ديبوج_يجنور_فرام` | `varname.utils.debug_ignore_frame` | دالة |
| `فارنام_وتيلس_ريتش_يكسك_ميساج` | `varname.utils.rich_exc_message` | دالة |
| `فارنام_وتيلس_ريكونستروكت_فونك_نود` | `varname.utils.reconstruct_func_node` | دالة |
| `فارنام_وتيلس_فارنام_استثناء` | `varname.utils.VarnameException` | دالة |
| `فارنام_وتيلس_فارنام_ريتريفينج_خطأ` | `varname.utils.VarnameRetrievingError` | دالة |
| `فارنام_وتيلس_فارنام_وارنينج` | `varname.utils.VarnameWarning` | دالة |
| `فارنام_وتيلس_فرام_مطابقات_مودول_حسب_يجنور_يد` | `varname.utils.frame_matches_module_by_ignore_id` | دالة |
| `فارنام_وتيلس_كوالنام_نون_فريد_خطأ` | `varname.utils.QualnameNonUniqueError` | دالة |
| `فارنام_وتيلس_لوكفور_بارينت_اسيجن` | `varname.utils.lookfor_parent_assign` | دالة |
| `فارنام_وتيلس_مولتي_تارجيت_اسيجنمينت_وارنينج` | `varname.utils.MultiTargetAssignmentWarning` | دالة |
| `فارنام_وتيلس_ميب_ديكوراتيد_فونكتيون_وارنينج` | `varname.utils.MaybeDecoratedFunctionWarning` | دالة |
| `فارنام_وتيلس_نود_اسم` | `varname.utils.node_name` | دالة |
| `فارنام_وتيلس_وسينج_يكسيك_وارنينج` | `varname.utils.UsingExecWarning` | دالة |
| `فارنام_وتيلس_يمبروبير_وس_خطأ` | `varname.utils.ImproperUseError` | دالة |
| `فارنام_يجنور_إنشاء_يجنور_يليم` | `varname.ignore.create_ignore_elem` | دالة |
| `فارنام_يجنور_يجنور_ديرنام` | `varname.ignore.IgnoreDirname` | دالة |
| `فارنام_يجنور_يجنور_ديرنام_طابق` | `varname.ignore.IgnoreDirname.match` | دالة |
| `فارنام_يجنور_يجنور_ديكوراتيد` | `varname.ignore.IgnoreDecorated` | دالة |
| `فارنام_يجنور_يجنور_ديكوراتيد_طابق` | `varname.ignore.IgnoreDecorated.match` | دالة |
| `فارنام_يجنور_يجنور_ستدليب` | `varname.ignore.IgnoreStdlib` | دالة |
| `فارنام_يجنور_يجنور_ستدليب_طابق` | `varname.ignore.IgnoreStdlib.match` | دالة |
| `فارنام_يجنور_يجنور_فقط_كوالنام` | `varname.ignore.IgnoreOnlyQualname` | دالة |
| `فارنام_يجنور_يجنور_فقط_كوالنام_طابق` | `varname.ignore.IgnoreOnlyQualname.match` | دالة |
| `فارنام_يجنور_يجنور_فونكتيون` | `varname.ignore.IgnoreFunction` | دالة |
| `فارنام_يجنور_يجنور_فونكتيون_طابق` | `varname.ignore.IgnoreFunction.match` | دالة |
| `فارنام_يجنور_يجنور_فيلينام` | `varname.ignore.IgnoreFilename` | دالة |
| `فارنام_يجنور_يجنور_فيلينام_طابق` | `varname.ignore.IgnoreFilename.match` | دالة |
| `فارنام_يجنور_يجنور_فيلينام_كوالنام` | `varname.ignore.IgnoreFilenameQualname` | دالة |
| `فارنام_يجنور_يجنور_فيلينام_كوالنام_طابق` | `varname.ignore.IgnoreFilenameQualname.match` | دالة |
| `فارنام_يجنور_يجنور_قائمة` | `varname.ignore.IgnoreList` | دالة |
| `فارنام_يجنور_يجنور_قائمة_إنشاء` | `varname.ignore.IgnoreList.create` | دالة |
| `فارنام_يجنور_يجنور_قائمة_جلب_فرام` | `varname.ignore.IgnoreList.get_frame` | دالة |
| `فارنام_يجنور_يجنور_قائمة_نيكستفرام_إلى_تشيك` | `varname.ignore.IgnoreList.nextframe_to_check` | دالة |
| `فارنام_يجنور_يجنور_مودول` | `varname.ignore.IgnoreModule` | دالة |
| `فارنام_يجنور_يجنور_مودول_طابق` | `varname.ignore.IgnoreModule.match` | دالة |
| `فارنام_يجنور_يجنور_مودول_كوالنام` | `varname.ignore.IgnoreModuleQualname` | دالة |
| `فارنام_يجنور_يجنور_مودول_كوالنام_طابق` | `varname.ignore.IgnoreModuleQualname.match` | دالة |
| `فارنام_يجنور_يجنور_يليم` | `varname.ignore.IgnoreElem` | دالة |
| `فارنام_يجنور_يجنور_يليم_طابق` | `varname.ignore.IgnoreElem.match` | دالة |
| `فارنام_وتيلس_مودول_يجنور_ID_NAME` | `varname.utils.MODULE_IGNORE_ID_NAME` | ثابت |
| `فارنام_يجنور_ستاندليب_PATH` | `varname.ignore.STANDLIB_PATH` | ثابت |

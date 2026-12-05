"""مولّد تلقائياً — مكتبة varname لـ APL.

مكتبة varname للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية varname، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VARNAME_FUNCS = {
    "فارنام_كور_ارجنام": "varname.core.argname",
    "فارنام_كور_فارنام": "varname.core.varname",
    "فارنام_كور_ناميوف": "varname.core.nameof",
    "فارنام_كور_ويل": "varname.core.will",
    "فارنام_هيلبيرس_جسوبج": "varname.helpers.jsobj",
    "فارنام_هيلبيرس_ديبوج": "varname.helpers.debug",
    "فارنام_هيلبيرس_ريجيستير": "varname.helpers.register",
    "فارنام_هيلبيرس_غلاف": "varname.helpers.Wrapper",
    "فارنام_هيلبيرس_يكسيك_كود": "varname.helpers.exec_code",
    "فارنام_وتيلس_إعداد": "varname.utils.config",
    "فارنام_وتيلس_اتاتش_يجنور_يد_إلى_مودول": "varname.utils.attach_ignore_id_to_module",
    "فارنام_وتيلس_ارجنود_ساورك": "varname.utils.argnode_source",
    "فارنام_وتيلس_جلب_ارجومينت_ساورسيس": "varname.utils.get_argument_sources",
    "فارنام_وتيلس_جلب_فونكتيون_كاليد_ارجنام": "varname.utils.get_function_called_argname",
    "فارنام_وتيلس_جلب_نود": "varname.utils.get_node",
    "فارنام_وتيلس_جلب_نود_حسب_فرام": "varname.utils.get_node_by_frame",
    "فارنام_وتيلس_ديبوج_يجنور_فرام": "varname.utils.debug_ignore_frame",
    "فارنام_وتيلس_ريتش_يكسك_ميساج": "varname.utils.rich_exc_message",
    "فارنام_وتيلس_ريكونستروكت_فونك_نود": "varname.utils.reconstruct_func_node",
    "فارنام_وتيلس_فارنام_استثناء": "varname.utils.VarnameException",
    "فارنام_وتيلس_فارنام_ريتريفينج_خطأ": "varname.utils.VarnameRetrievingError",
    "فارنام_وتيلس_فارنام_وارنينج": "varname.utils.VarnameWarning",
    "فارنام_وتيلس_فرام_مطابقات_مودول_حسب_يجنور_يد": "varname.utils.frame_matches_module_by_ignore_id",
    "فارنام_وتيلس_كوالنام_نون_فريد_خطأ": "varname.utils.QualnameNonUniqueError",
    "فارنام_وتيلس_لوكفور_بارينت_اسيجن": "varname.utils.lookfor_parent_assign",
    "فارنام_وتيلس_مولتي_تارجيت_اسيجنمينت_وارنينج": "varname.utils.MultiTargetAssignmentWarning",
    "فارنام_وتيلس_ميب_ديكوراتيد_فونكتيون_وارنينج": "varname.utils.MaybeDecoratedFunctionWarning",
    "فارنام_وتيلس_نود_اسم": "varname.utils.node_name",
    "فارنام_وتيلس_وسينج_يكسيك_وارنينج": "varname.utils.UsingExecWarning",
    "فارنام_وتيلس_يمبروبير_وس_خطأ": "varname.utils.ImproperUseError",
    "فارنام_يجنور_إنشاء_يجنور_يليم": "varname.ignore.create_ignore_elem",
    "فارنام_يجنور_يجنور_ديرنام": "varname.ignore.IgnoreDirname",
    "فارنام_يجنور_يجنور_ديرنام_طابق": "varname.ignore.IgnoreDirname.match",
    "فارنام_يجنور_يجنور_ديكوراتيد": "varname.ignore.IgnoreDecorated",
    "فارنام_يجنور_يجنور_ديكوراتيد_طابق": "varname.ignore.IgnoreDecorated.match",
    "فارنام_يجنور_يجنور_ستدليب": "varname.ignore.IgnoreStdlib",
    "فارنام_يجنور_يجنور_ستدليب_طابق": "varname.ignore.IgnoreStdlib.match",
    "فارنام_يجنور_يجنور_فقط_كوالنام": "varname.ignore.IgnoreOnlyQualname",
    "فارنام_يجنور_يجنور_فقط_كوالنام_طابق": "varname.ignore.IgnoreOnlyQualname.match",
    "فارنام_يجنور_يجنور_فونكتيون": "varname.ignore.IgnoreFunction",
    "فارنام_يجنور_يجنور_فونكتيون_طابق": "varname.ignore.IgnoreFunction.match",
    "فارنام_يجنور_يجنور_فيلينام": "varname.ignore.IgnoreFilename",
    "فارنام_يجنور_يجنور_فيلينام_طابق": "varname.ignore.IgnoreFilename.match",
    "فارنام_يجنور_يجنور_فيلينام_كوالنام": "varname.ignore.IgnoreFilenameQualname",
    "فارنام_يجنور_يجنور_فيلينام_كوالنام_طابق": "varname.ignore.IgnoreFilenameQualname.match",
    "فارنام_يجنور_يجنور_قائمة": "varname.ignore.IgnoreList",
    "فارنام_يجنور_يجنور_قائمة_إنشاء": "varname.ignore.IgnoreList.create",
    "فارنام_يجنور_يجنور_قائمة_جلب_فرام": "varname.ignore.IgnoreList.get_frame",
    "فارنام_يجنور_يجنور_قائمة_نيكستفرام_إلى_تشيك": "varname.ignore.IgnoreList.nextframe_to_check",
    "فارنام_يجنور_يجنور_مودول": "varname.ignore.IgnoreModule",
    "فارنام_يجنور_يجنور_مودول_طابق": "varname.ignore.IgnoreModule.match",
    "فارنام_يجنور_يجنور_مودول_كوالنام": "varname.ignore.IgnoreModuleQualname",
    "فارنام_يجنور_يجنور_مودول_كوالنام_طابق": "varname.ignore.IgnoreModuleQualname.match",
    "فارنام_يجنور_يجنور_يليم": "varname.ignore.IgnoreElem",
    "فارنام_يجنور_يجنور_يليم_طابق": "varname.ignore.IgnoreElem.match",
}

VARNAME_CONSTS = {
    "فارنام_وتيلس_مودول_يجنور_ID_NAME": "varname.utils.MODULE_IGNORE_ID_NAME",
    "فارنام_يجنور_ستاندليب_PATH": "varname.ignore.STANDLIB_PATH",
}

IMPORT_MODULES = ['varname', 'varname.core', 'varname.helpers', 'varname.ignore', 'varname.utils']
IMPORT_CHECK = r"(?<![\w.])(?:varname)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VARNAME_HELP = [
    "# varname - مكتبة varname للغة APL",
]

_VARNAME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _varname_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VARNAME_CONSTS:
        return VARNAME_CONSTS[word]
    if word in VARNAME_FUNCS:
        return VARNAME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VARNAME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VARNAME_TOKEN.sub(_varname_replace, text)

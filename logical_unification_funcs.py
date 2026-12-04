"""مولّد تلقائياً — مكتبة logical_unification لـ APL.

مكتبة unification للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unification، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGICAL_UNIFICATION_FUNCS = {
    "ونيفيكاتيون_طابق_ديسباتشير": "unification.match.Dispatcher",
    "ونيفيكاتيون_طابق_ديسباتشير_أضف": "unification.match.Dispatcher.add",
    "ونيفيكاتيون_طابق_ديسباتشير_ريجيستير": "unification.match.Dispatcher.register",
    "ونيفيكاتيون_طابق_ديسباتشير_ريسولف": "unification.match.Dispatcher.resolve",
    "ونيفيكاتيون_طابق_سوبيرسيديس": "unification.match.supercedes",
    "ونيفيكاتيون_طابق_طابق": "unification.match.match",
    "ونيفيكاتيون_طابق_فار_ديسباتشير": "unification.match.VarDispatcher",
    "ونيفيكاتيون_طابق_ورديرينج": "unification.match.ordering",
    "ونيفيكاتيون_طابق_يدج": "unification.match.edge",
    "ونيفيكاتيون_فاريابل_L_فار_نوع": "unification.variable.LVarType",
    "ونيفيكاتيون_فاريابل_فار": "unification.variable.Var",
    "ونيفيكاتيون_فاريابل_فارس": "unification.variable.vars",
    "ونيفيكاتيون_فاريابل_فاريابليس": "unification.variable.variables",
    "ونيفيكاتيون_فاريابل_يسفار": "unification.variable.isvar",
    "ونيفيكاتيون_كور_تدفق_يفال": "unification.core.stream_eval",
    "ونيفيكاتيون_كور_ديبوج_ونيفي": "unification.core.debug_unify",
    "ونيفيكاتيون_كور_ونجراوند_L_فار_استثناء": "unification.core.UngroundLVarException",
    "ونيفيكاتيون_كور_ونجراوند_لفارس": "unification.core.unground_lvars",
    "ونيفيكاتيون_كور_ونيفي_نو_طبّق": "unification.core.unify_NoMap",
    "ونيفيكاتيون_كور_يسجراوند": "unification.core.isground",
    "ونيفيكاتيون_مور_ونيفيابل": "unification.more.unifiable",
    "ونيفيكاتيون_وتيلس_اعكس_قاموس": "unification.utils.reverse_dict",
    "ونيفيكاتيون_وتيلس_ترانسيتيف_جلب": "unification.utils.transitive_get",
    "ونيفيكاتيون_وتيلس_فريز": "unification.utils.freeze",
}

LOGICAL_UNIFICATION_CONSTS = {
}

IMPORT_MODULES = ['unification', 'unification.core', 'unification.match', 'unification.more', 'unification.utils', 'unification.variable']
IMPORT_CHECK = r"(?<![\w.])(?:unification)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGICAL_UNIFICATION_HELP = [
    "# logical_unification - مكتبة unification للغة APL",
]

_LOGICAL_UNIFICATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logical_unification_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGICAL_UNIFICATION_CONSTS:
        return LOGICAL_UNIFICATION_CONSTS[word]
    if word in LOGICAL_UNIFICATION_FUNCS:
        return LOGICAL_UNIFICATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGICAL_UNIFICATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGICAL_UNIFICATION_TOKEN.sub(_logical_unification_replace, text)

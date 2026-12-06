"""مولّد تلقائياً — مكتبة llist لـ APL.

مكتبة llist للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llist، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLIST_FUNCS = {
    "ليست_دليست": "llist.dllist",
    "ليست_دليست_أدرج": "llist.dllist.insert",
    "ليست_دليست_ألحق": "llist.dllist.append",
    "ليست_دليست_ابيندريغت": "llist.dllist.appendright",
    "ليست_دليست_ابيندليفت": "llist.dllist.appendleft",
    "ليست_دليست_ابيندنود": "llist.dllist.appendnode",
    "ليست_دليست_احذف": "llist.dllist.remove",
    "ليست_دليست_اسحب": "llist.dllist.pop",
    "ليست_دليست_امسح": "llist.dllist.clear",
    "ليست_دليست_بوبريغت": "llist.dllist.popright",
    "ليست_دليست_بوبليفت": "llist.dllist.popleft",
    "ليست_دليست_دوّر": "llist.dllist.rotate",
    "ليست_دليست_مدّد": "llist.dllist.extend",
    "ليست_دليست_نوديت": "llist.dllist.nodeat",
    "ليست_دليست_يتيرفالويس": "llist.dllist.itervalues",
    "ليست_دليست_يتيرنوديس": "llist.dllist.iternodes",
    "ليست_دليست_يكستيندريغت": "llist.dllist.extendright",
    "ليست_دليست_يكستيندليفت": "llist.dllist.extendleft",
    "ليست_دليست_ينسيرتافتير": "llist.dllist.insertafter",
    "ليست_دليست_ينسيرتبيفور": "llist.dllist.insertbefore",
    "ليست_دليست_ينسيرتنود": "llist.dllist.insertnode",
    "ليست_دليست_ينسيرتنوديبيفور": "llist.dllist.insertnodebefore",
    "ليست_دليست_ينسيرتنوديفتير": "llist.dllist.insertnodeafter",
    "ليست_دليستنود": "llist.dllistnode",
    "ليست_دليستنوديتيراتور": "llist.dllistnodeiterator",
    "ليست_دليستيتيراتور": "llist.dllistiterator",
    "ليست_سليست": "llist.sllist",
    "ليست_سليست_ألحق": "llist.sllist.append",
    "ليست_سليست_ابيندريغت": "llist.sllist.appendright",
    "ليست_سليست_ابيندليفت": "llist.sllist.appendleft",
    "ليست_سليست_ابيندنود": "llist.sllist.appendnode",
    "ليست_سليست_احذف": "llist.sllist.remove",
    "ليست_سليست_اسحب": "llist.sllist.pop",
    "ليست_سليست_امسح": "llist.sllist.clear",
    "ليست_سليست_بوبريغت": "llist.sllist.popright",
    "ليست_سليست_بوبليفت": "llist.sllist.popleft",
    "ليست_سليست_دوّر": "llist.sllist.rotate",
    "ليست_سليست_مدّد": "llist.sllist.extend",
    "ليست_سليست_نوديت": "llist.sllist.nodeat",
    "ليست_سليست_يتيرفالويس": "llist.sllist.itervalues",
    "ليست_سليست_يتيرنوديس": "llist.sllist.iternodes",
    "ليست_سليست_يكستيندريغت": "llist.sllist.extendright",
    "ليست_سليست_يكستيندليفت": "llist.sllist.extendleft",
    "ليست_سليست_ينسيرتافتير": "llist.sllist.insertafter",
    "ليست_سليست_ينسيرتبيفور": "llist.sllist.insertbefore",
    "ليست_سليست_ينسيرتنوديبيفور": "llist.sllist.insertnodebefore",
    "ليست_سليست_ينسيرتنوديفتير": "llist.sllist.insertnodeafter",
    "ليست_سليستنود": "llist.sllistnode",
    "ليست_سليستنوديتيراتور": "llist.sllistnodeiterator",
    "ليست_سليستيتيراتور": "llist.sllistiterator",
}

LLIST_CONSTS = {
}

IMPORT_MODULES = ['llist']
IMPORT_CHECK = r"(?<![\w.])(?:llist)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLIST_HELP = [
    "# llist - مكتبة llist للغة APL",
]

_LLIST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llist_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLIST_CONSTS:
        return LLIST_CONSTS[word]
    if word in LLIST_FUNCS:
        return LLIST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLIST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLIST_TOKEN.sub(_llist_replace, text)

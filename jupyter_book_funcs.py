"""مولّد تلقائياً — مكتبة jupyter_book لـ APL.

مكتبة jupyter_book للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_book، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_BOOK_FUNCS = {
    "جوبيتير_بوك_نودينف_إنشاء_نودينف": "jupyter_book.nodeenv.create_nodeenv",
    "جوبيتير_بوك_نودينف_اسك_إلى_ينستال_نود": "jupyter_book.nodeenv.ask_to_install_node",
    "جوبيتير_بوك_نودينف_بيرميسيون_دينيد_خطأ": "jupyter_book.nodeenv.PermissionDeniedError",
    "جوبيتير_بوك_نودينف_جد_فاليد_نود": "jupyter_book.nodeenv.find_valid_node",
    "جوبيتير_بوك_نودينف_جد_نودينف_مسار": "jupyter_book.nodeenv.find_nodeenv_path",
    "جوبيتير_بوك_نودينف_جد_ينستاليد_نود": "jupyter_book.nodeenv.find_installed_node",
    "جوبيتير_بوك_نودينف_جلب_تريبل_نود_فيرسيون": "jupyter_book.nodeenv.get_triple_node_version",
    "جوبيتير_بوك_نودينف_نود_فيرسيون_خطأ": "jupyter_book.nodeenv.NodeVersionError",
    "جوبيتير_بوك_نودينف_نود_ينف_كريتيون_خطأ": "jupyter_book.nodeenv.NodeEnvCreationError",
    "جوبيتير_بوك_نودينف_هل_نوافذ": "jupyter_book.nodeenv.is_windows",
}

JUPYTER_BOOK_CONSTS = {
    "جوبيتير_بوك_نودينف_ينستال_نودينف_KEY": "jupyter_book.nodeenv.INSTALL_NODEENV_KEY",
}

IMPORT_MODULES = ['jupyter_book', 'jupyter_book.nodeenv']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_book)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_BOOK_HELP = [
    "# jupyter_book - مكتبة jupyter_book للغة APL",
]

_JUPYTER_BOOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_book_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_BOOK_CONSTS:
        return JUPYTER_BOOK_CONSTS[word]
    if word in JUPYTER_BOOK_FUNCS:
        return JUPYTER_BOOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_BOOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_BOOK_TOKEN.sub(_jupyter_book_replace, text)

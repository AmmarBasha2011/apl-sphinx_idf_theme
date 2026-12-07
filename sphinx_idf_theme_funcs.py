"""مولّد تلقائياً — مكتبة sphinx_idf_theme لـ APL.

مكتبة sphinx_idf_theme للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_idf_theme، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_IDF_THEME_FUNCS = {
    "سفينكس_يدف_ثيم_إعداد_ينيتياتيد": "sphinx_idf_theme.config_initiated",
    "سفينكس_يدف_ثيم_جلب_هتمل_ثيم_مسار": "sphinx_idf_theme.get_html_theme_path",
    "سفينكس_يدف_ثيم_سيتوب": "sphinx_idf_theme.setup",
    "سفينكس_يدف_ثيم_مدّد_هتمل_كونتيكست": "sphinx_idf_theme.extend_html_context",
    "سفينكس_يدف_ثيم_ينجيكت_تيمبلات_كونتيكست": "sphinx_idf_theme.inject_template_context",
}

SPHINX_IDF_THEME_CONSTS = {
}

IMPORT_MODULES = ['sphinx_idf_theme']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_idf_theme)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_IDF_THEME_HELP = [
    "# sphinx_idf_theme - مكتبة sphinx_idf_theme للغة APL",
]

_SPHINX_IDF_THEME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_idf_theme_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_IDF_THEME_CONSTS:
        return SPHINX_IDF_THEME_CONSTS[word]
    if word in SPHINX_IDF_THEME_FUNCS:
        return SPHINX_IDF_THEME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_IDF_THEME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_IDF_THEME_TOKEN.sub(_sphinx_idf_theme_replace, text)

"""مولّد تلقائياً — مكتبة textual_autocomplete لـ APL.

مكتبة textual_autocomplete للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textual_autocomplete، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTUAL_AUTOCOMPLETE_FUNCS = {
    "تيكستوال_اوتوكومبليت_فوزي_سيرتش_فوزي_سيرتش": "textual_autocomplete.fuzzy_search.FuzzySearch",
    "تيكستوال_اوتوكومبليت_فوزي_سيرتش_فوزي_سيرتش_جلب_أول_ليتيرس": "textual_autocomplete.fuzzy_search.FuzzySearch.get_first_letters",
    "تيكستوال_اوتوكومبليت_فوزي_سيرتش_فوزي_سيرتش_سكور": "textual_autocomplete.fuzzy_search.FuzzySearch.score",
    "تيكستوال_اوتوكومبليت_فوزي_سيرتش_فوزي_سيرتش_طابق": "textual_autocomplete.fuzzy_search.FuzzySearch.match",
    "تيكستوال_اوتوكومبليت_فوزي_سيرتش_ماتشير": "textual_autocomplete.fuzzy_search.Matcher",
    "تيكستوال_اوتوكومبليت_فوزي_سيرتش_ماتشير_طابق": "textual_autocomplete.fuzzy_search.Matcher.match",
    "تيكستوال_اوتوكومبليت_فوزي_سيرتش_ماتشير_هيغليغت": "textual_autocomplete.fuzzy_search.Matcher.highlight",
}

TEXTUAL_AUTOCOMPLETE_CONSTS = {
}

IMPORT_MODULES = ['textual_autocomplete', 'textual_autocomplete.fuzzy_search']
IMPORT_CHECK = r"(?<![\w.])(?:textual_autocomplete)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTUAL_AUTOCOMPLETE_HELP = [
    "# textual_autocomplete - مكتبة textual_autocomplete للغة APL",
]

_TEXTUAL_AUTOCOMPLETE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textual_autocomplete_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTUAL_AUTOCOMPLETE_CONSTS:
        return TEXTUAL_AUTOCOMPLETE_CONSTS[word]
    if word in TEXTUAL_AUTOCOMPLETE_FUNCS:
        return TEXTUAL_AUTOCOMPLETE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTUAL_AUTOCOMPLETE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTUAL_AUTOCOMPLETE_TOKEN.sub(_textual_autocomplete_replace, text)

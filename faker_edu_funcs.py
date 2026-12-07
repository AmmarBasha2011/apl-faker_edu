"""مولّد تلقائياً — مكتبة faker_edu لـ APL.

مكتبة faker_edu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية faker_edu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAKER_EDU_FUNCS = {
    "فاكير_يدو_بروفيدير": "faker_edu.Provider",
    "فاكير_يدو_بروفيدير_اكاديميك_ديسيبلين": "faker_edu.Provider.academic_discipline",
    "فاكير_يدو_بروفيدير_ديبارتمينت_اسم": "faker_edu.Provider.department_name",
    "فاكير_يدو_بروفيدير_سبورت": "faker_edu.Provider.sport",
    "فاكير_يدو_بروفيدير_فاسيليتي_اسم": "faker_edu.Provider.facility_name",
    "فاكير_يدو_بروفيدير_فاكولتي_بوسيتيون": "faker_edu.Provider.faculty_position",
    "فاكير_يدو_بروفيدير_فاكولتي_تيتل": "faker_edu.Provider.faculty_title",
    "فاكير_يدو_بروفيدير_كوليج_اسم": "faker_edu.Provider.college_name",
    "فاكير_يدو_بروفيدير_هيغستشول_اسم": "faker_edu.Provider.highschool_name",
    "فاكير_يدو_بروفيدير_ينستيتوتيون_اسم": "faker_edu.Provider.institution_name",
}

FAKER_EDU_CONSTS = {
    "فاكير_يدو_FALSE": "faker_edu.FALSE",
    "فاكير_يدو_TRUE": "faker_edu.TRUE",
}

IMPORT_MODULES = ['faker_edu']
IMPORT_CHECK = r"(?<![\w.])(?:faker_edu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAKER_EDU_HELP = [
    "# faker_edu - مكتبة faker_edu للغة APL",
]

_FAKER_EDU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _faker_edu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAKER_EDU_CONSTS:
        return FAKER_EDU_CONSTS[word]
    if word in FAKER_EDU_FUNCS:
        return FAKER_EDU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAKER_EDU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAKER_EDU_TOKEN.sub(_faker_edu_replace, text)

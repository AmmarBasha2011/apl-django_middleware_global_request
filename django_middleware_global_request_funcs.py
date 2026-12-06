"""مولّد تلقائياً — مكتبة django_middleware_global_request لـ APL.

مكتبة django_middleware_global_request للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_middleware_global_request، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_MIDDLEWARE_GLOBAL_REQUEST_FUNCS = {
    "دجانجو_ميدليوار_جلوبال_ريكويست_ابس_دجانجو_ميدليوار_جلوبال_ريكويست_إعداد": "django_middleware_global_request.apps.DjangoMiddlewareGlobalRequestConfig",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلب_ريكويست": "django_middleware_global_request.middleware.get_request",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست": "django_middleware_global_request.middleware.GlobalRequest",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست_ريسيت": "django_middleware_global_request.middleware.GlobalRequest.reset",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست_ستوراج": "django_middleware_global_request.middleware.GlobalRequestStorage",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست_ستوراج_جلب": "django_middleware_global_request.middleware.GlobalRequestStorage.get",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست_ستوراج_جلب_وسير": "django_middleware_global_request.middleware.GlobalRequestStorage.get_user",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست_ستوراج_ريكوفير": "django_middleware_global_request.middleware.GlobalRequestStorage.recover",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست_ستوراج_ضبط": "django_middleware_global_request.middleware.GlobalRequestStorage.set",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست_ستوراج_ضبط_وسير": "django_middleware_global_request.middleware.GlobalRequestStorage.set_user",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست_ضبط": "django_middleware_global_request.middleware.GlobalRequest.set",
    "دجانجو_ميدليوار_جلوبال_ريكويست_ميدليوار_جلوبال_ريكويست_ميدليوار": "django_middleware_global_request.middleware.GlobalRequestMiddleware",
}

DJANGO_MIDDLEWARE_GLOBAL_REQUEST_CONSTS = {
}

IMPORT_MODULES = ['django_middleware_global_request', 'django_middleware_global_request.apps', 'django_middleware_global_request.middleware']
IMPORT_CHECK = r"(?<![\w.])(?:django_middleware_global_request)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_MIDDLEWARE_GLOBAL_REQUEST_HELP = [
    "# django_middleware_global_request - مكتبة django_middleware_global_request للغة APL",
]

_DJANGO_MIDDLEWARE_GLOBAL_REQUEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_middleware_global_request_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_MIDDLEWARE_GLOBAL_REQUEST_CONSTS:
        return DJANGO_MIDDLEWARE_GLOBAL_REQUEST_CONSTS[word]
    if word in DJANGO_MIDDLEWARE_GLOBAL_REQUEST_FUNCS:
        return DJANGO_MIDDLEWARE_GLOBAL_REQUEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_MIDDLEWARE_GLOBAL_REQUEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_MIDDLEWARE_GLOBAL_REQUEST_TOKEN.sub(_django_middleware_global_request_replace, text)

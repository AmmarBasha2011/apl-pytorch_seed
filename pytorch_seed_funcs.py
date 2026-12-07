"""مولّد تلقائياً — مكتبة pytorch_seed لـ APL.

مكتبة pytorch_seed للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytorch_seed، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTORCH_SEED_FUNCS = {
    "بيتورتش_سيد_RNG_حالة": "pytorch_seed.RNGState",
    "بيتورتش_سيد_RNG_حالة_ريستور": "pytorch_seed.RNGState.restore",
    "بيتورتش_سيد_RNG_حالة_ساف": "pytorch_seed.RNGState.save",
    "بيتورتش_سيد_سافيد_RNG": "pytorch_seed.SavedRNG",
    "بيتورتش_سيد_سيد": "pytorch_seed.seed",
}

PYTORCH_SEED_CONSTS = {
}

IMPORT_MODULES = ['pytorch_seed']
IMPORT_CHECK = r"(?<![\w.])(?:pytorch_seed)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTORCH_SEED_HELP = [
    "# pytorch_seed - مكتبة pytorch_seed للغة APL",
]

_PYTORCH_SEED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytorch_seed_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTORCH_SEED_CONSTS:
        return PYTORCH_SEED_CONSTS[word]
    if word in PYTORCH_SEED_FUNCS:
        return PYTORCH_SEED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTORCH_SEED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTORCH_SEED_TOKEN.sub(_pytorch_seed_replace, text)

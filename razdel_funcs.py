"""مولّد تلقائياً — مكتبة razdel لـ APL.

مكتبة razdel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية razdel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAZDEL_FUNCS = {
    "رازديل_رول_رول": "razdel.rule.Rule",
    "رازديل_رول_فونكتيون_رول": "razdel.rule.FunctionRule",
    "رازديل_ريكورد_ريكورد": "razdel.record.Record",
    "رازديل_ريكورد_مخزّن_بروبيرتي": "razdel.record.cached_property",
    "رازديل_سوبسترينج_جد_سوبسترينجس": "razdel.substring.find_substrings",
    "رازديل_سوبسترينج_سوبسترينج": "razdel.substring.Substring",
    "رازديل_سيجمينتيرس_أساس_ديبوج_سيجمينتير": "razdel.segmenters.base.DebugSegmenter",
    "رازديل_سيجمينتيرس_أساس_ديبوج_سيجمينتير_اربط": "razdel.segmenters.base.DebugSegmenter.join",
    "رازديل_سيجمينتيرس_أساس_ساف_التالي": "razdel.segmenters.base.safe_next",
    "رازديل_سيجمينتيرس_أساس_سيجمينتير": "razdel.segmenters.base.Segmenter",
    "رازديل_سيجمينتيرس_أساس_سيجمينتير_اربط": "razdel.segmenters.base.Segmenter.join",
    "رازديل_سيجمينتيرس_أساس_سيجمينتير_سيجمينت": "razdel.segmenters.base.Segmenter.segment",
    "رازديل_سيجمينتيرس_سوكر_بارس_زوج_سوكرس": "razdel.segmenters.sokr.parse_pair_sokrs",
    "رازديل_سيجمينتيرس_سوكر_بارس_سوكرس": "razdel.segmenters.sokr.parse_sokrs",
    "رازديل_قسّم_سبليتير": "razdel.split.Splitter",
    "رازديل_قسّم_قسّم": "razdel.split.Split",
}

RAZDEL_CONSTS = {
    "رازديل_رول_JOIN": "razdel.rule.JOIN",
    "رازديل_رول_SPLIT": "razdel.rule.SPLIT",
    "رازديل_سيجمينتيرس_أساس_JOIN": "razdel.segmenters.base.JOIN",
    "رازديل_سيجمينتيرس_بونكت_CLOSE_براكيتس": "razdel.segmenters.punct.CLOSE_BRACKETS",
    "رازديل_سيجمينتيرس_بونكت_CLOSE_كوتيس": "razdel.segmenters.punct.CLOSE_QUOTES",
    "رازديل_سيجمينتيرس_بونكت_OPEN_براكيتس": "razdel.segmenters.punct.OPEN_BRACKETS",
    "رازديل_سيجمينتيرس_بونكت_OPEN_كوتيس": "razdel.segmenters.punct.OPEN_QUOTES",
    "رازديل_سيجمينتيرس_بونكت_باوندس": "razdel.segmenters.punct.BOUNDS",
    "رازديل_سيجمينتيرس_بونكت_براكيتس": "razdel.segmenters.punct.BRACKETS",
    "رازديل_سيجمينتيرس_بونكت_جينيريك_كوتيس": "razdel.segmenters.punct.GENERIC_QUOTES",
    "رازديل_سيجمينتيرس_بونكت_داشيس": "razdel.segmenters.punct.DASHES",
    "رازديل_سيجمينتيرس_بونكت_سميليس": "razdel.segmenters.punct.SMILES",
    "رازديل_سيجمينتيرس_بونكت_كوتيس": "razdel.segmenters.punct.QUOTES",
    "رازديل_سيجمينتيرس_بونكت_يندينجس": "razdel.segmenters.punct.ENDINGS",
}

IMPORT_MODULES = ['razdel', 'razdel.record', 'razdel.rule', 'razdel.segmenters.base', 'razdel.segmenters.punct', 'razdel.segmenters.sentenize', 'razdel.segmenters.sokr', 'razdel.segmenters.tokenize', 'razdel.split', 'razdel.substring']
IMPORT_CHECK = r"(?<![\w.])(?:razdel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAZDEL_HELP = [
    "# razdel - مكتبة razdel للغة APL",
]

_RAZDEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _razdel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAZDEL_CONSTS:
        return RAZDEL_CONSTS[word]
    if word in RAZDEL_FUNCS:
        return RAZDEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAZDEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAZDEL_TOKEN.sub(_razdel_replace, text)

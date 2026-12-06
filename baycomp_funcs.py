"""مولّد تلقائياً — مكتبة baycomp لـ APL.

مكتبة baycomp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية baycomp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BAYCOMP_FUNCS = {
    "بيكومب_سينجل_بوستيريور": "baycomp.single.Posterior",
    "بيكومب_سينجل_بوستيريور_بروبس": "baycomp.single.Posterior.probs",
    "بيكومب_سينجل_بوستيريور_بلوت": "baycomp.single.Posterior.plot",
    "بيكومب_سينجل_تو_عند_سينجل": "baycomp.single.two_on_single",
    "بيكومب_سينجل_كوريلاتيد_T_تيست": "baycomp.single.CorrelatedTTest",
    "بيكومب_سينجل_كوريلاتيد_T_تيست_بروبس": "baycomp.single.CorrelatedTTest.probs",
    "بيكومب_سينجل_كوريلاتيد_T_تيست_بلوت": "baycomp.single.CorrelatedTTest.plot",
    "بيكومب_سينجل_كوريلاتيد_T_تيست_عينة": "baycomp.single.CorrelatedTTest.sample",
    "بيكومب_سينجل_كوريلاتيد_T_تيست_كومبوت_إحصاءات": "baycomp.single.CorrelatedTTest.compute_statistics",
    "بيكومب_مولتيبل_بوستيريور": "baycomp.multiple.Posterior",
    "بيكومب_مولتيبل_بوستيريور_بروبس": "baycomp.multiple.Posterior.probs",
    "بيكومب_مولتيبل_بوستيريور_بلوت": "baycomp.multiple.Posterior.plot",
    "بيكومب_مولتيبل_بوستيريور_بلوت_سيمبليكس": "baycomp.multiple.Posterior.plot_simplex",
    "بيكومب_مولتيبل_بوستيريور_بلوت_هيستوجرام": "baycomp.multiple.Posterior.plot_histogram",
    "بيكومب_مولتيبل_تو_عند_مولتيبل": "baycomp.multiple.two_on_multiple",
    "بيكومب_مولتيبل_تيست": "baycomp.multiple.Test",
    "بيكومب_مولتيبل_تيست_بروبس": "baycomp.multiple.Test.probs",
    "بيكومب_مولتيبل_تيست_بلوت": "baycomp.multiple.Test.plot",
    "بيكومب_مولتيبل_تيست_بلوت_سيمبليكس": "baycomp.multiple.Test.plot_simplex",
    "بيكومب_مولتيبل_تيست_بلوت_هيستوجرام": "baycomp.multiple.Test.plot_histogram",
    "بيكومب_مولتيبل_تيست_عينة": "baycomp.multiple.Test.sample",
    "بيكومب_مولتيبل_سيجن_تيست": "baycomp.multiple.SignTest",
    "بيكومب_مولتيبل_سيجن_تيست_عينة": "baycomp.multiple.SignTest.sample",
    "بيكومب_مولتيبل_سيجنيد_رانك_تيست": "baycomp.multiple.SignedRankTest",
    "بيكومب_مولتيبل_سيجنيد_رانك_تيست_عينة": "baycomp.multiple.SignedRankTest.sample",
    "بيكومب_مولتيبل_هيرارتشيكال_تيست": "baycomp.multiple.HierarchicalTest",
    "بيكومب_مولتيبل_هيرارتشيكال_تيست_عينة": "baycomp.multiple.HierarchicalTest.sample",
    "بيكومب_وتيلس_استدعاء_شورتكوت": "baycomp.utils.call_shortcut",
    "بيكومب_وتيلس_تشيك_ارجس": "baycomp.utils.check_args",
    "بيكومب_وتيلس_سيبورن_بلت": "baycomp.utils.seaborn_plt",
}

BAYCOMP_CONSTS = {
    "بيكومب_مولتيبل_تيست_LEFT": "baycomp.multiple.Test.LEFT",
    "بيكومب_مولتيبل_تيست_RIGHT": "baycomp.multiple.Test.RIGHT",
    "بيكومب_مولتيبل_تيست_ROPE": "baycomp.multiple.Test.ROPE",
}

IMPORT_MODULES = ['baycomp', 'baycomp.multiple', 'baycomp.single', 'baycomp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:baycomp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BAYCOMP_HELP = [
    "# baycomp - مكتبة baycomp للغة APL",
]

_BAYCOMP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _baycomp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BAYCOMP_CONSTS:
        return BAYCOMP_CONSTS[word]
    if word in BAYCOMP_FUNCS:
        return BAYCOMP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BAYCOMP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BAYCOMP_TOKEN.sub(_baycomp_replace, text)

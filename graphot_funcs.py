"""مولّد تلقائياً — مكتبة graphot لـ APL.

مكتبة graphot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graphot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPHOT_FUNCS = {
    "جرافوت_أنواع_OT_إعداد": "graphot.types.OTConfig",
    "جرافوت_أنواع_OT_بروبليم": "graphot.types.OTProblem",
    "جرافوت_أنواع_OT_حالة": "graphot.types.OTState",
    "جرافوت_أنواع_OT_حالة_بريمال_نورم": "graphot.types.OTState.primal_norm",
    "جرافوت_أنواع_OT_ديبوج_تراك": "graphot.types.OTDebugTrace",
    "جرافوت_أنواع_OT_سولوتيون": "graphot.types.OTSolution",
    "جرافوت_أنواع_جراف_سبيك": "graphot.types.GraphSpec",
    "جرافوت_أنواع_جراف_سبيك_فروم_ديريكتيد_راتيس": "graphot.types.GraphSpec.from_directed_rates",
    "جرافوت_أنواع_جراف_سبيك_فروم_ونديريكتيد_ويغتس": "graphot.types.GraphSpec.from_undirected_weights",
    "جرافوت_أنواع_وقت_ديسكريتيزاتيون": "graphot.types.TimeDiscretization",
    "جرافوت_جراف_بويلد_جراف_فروم_ديريكتيد_راتيس": "graphot.graph.build_graph_from_directed_rates",
    "جرافوت_جراف_بويلد_جراف_فروم_ونديريكتيد_ويغتس": "graphot.graph.build_graph_from_undirected_weights",
    "جرافوت_سولفير_سولف_وت": "graphot.solver.solve_ot",
    "جرافوت_سولفير_كومبوت_اكتيون": "graphot.solver.compute_action",
    "جرافوت_مينس_سجل_متوسط_وبس": "graphot.means.LogMeanOps",
    "جرافوت_مينس_سجل_متوسط_وبس_بروجيكت_ك_توب": "graphot.means.LogMeanOps.project_k_top",
    "جرافوت_مينس_سجل_متوسط_وبس_ثيتا": "graphot.means.LogMeanOps.theta",
    "جرافوت_مينس_سجل_متوسط_وبس_دثيتا_دت": "graphot.means.LogMeanOps.dtheta_dt",
    "جرافوت_مينس_سجل_متوسط_وبس_دثيتا_دس": "graphot.means.LogMeanOps.dtheta_ds",
    "جرافوت_مينس_سجل_متوسط_وبس_وريجين_سوبيرجراد_يحتوي": "graphot.means.LogMeanOps.origin_supergrad_contains",
    "جرافوت_مينس_متوسط_وبس": "graphot.means.MeanOps",
    "جرافوت_مينس_متوسط_وبس_بروجيكت_ك_توب": "graphot.means.MeanOps.project_k_top",
    "جرافوت_مينس_متوسط_وبس_ثيتا": "graphot.means.MeanOps.theta",
    "جرافوت_مينس_متوسط_وبس_دثيتا_دت": "graphot.means.MeanOps.dtheta_dt",
    "جرافوت_مينس_متوسط_وبس_دثيتا_دس": "graphot.means.MeanOps.dtheta_ds",
    "جرافوت_مينس_متوسط_وبس_وريجين_سوبيرجراد_يحتوي": "graphot.means.MeanOps.origin_supergrad_contains",
}

GRAPHOT_CONSTS = {
    "جرافوت_أنواع_TYPE_تشيكينج": "graphot.types.TYPE_CHECKING",
}

IMPORT_MODULES = ['graphot', 'graphot.graph', 'graphot.means', 'graphot.solver', 'graphot.types']
IMPORT_CHECK = r"(?<![\w.])(?:graphot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPHOT_HELP = [
    "# graphot - مكتبة graphot للغة APL",
]

_GRAPHOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graphot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPHOT_CONSTS:
        return GRAPHOT_CONSTS[word]
    if word in GRAPHOT_FUNCS:
        return GRAPHOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPHOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPHOT_TOKEN.sub(_graphot_replace, text)

"""مولّد تلقائياً — مكتبة aevyra_origin لـ APL.

مكتبة aevyra_origin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aevyra_origin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AEVYRA_ORIGIN_FUNCS = {
    "ايفيرا_وريجين_ابلاتيون_ابلاتيون_خطأ": "aevyra_origin.ablation.AblationError",
    "ايفيرا_وريجين_ابلاتيون_شغّل_ابلاتيون": "aevyra_origin.ablation.run_ablation",
    "ايفيرا_وريجين_برومبتس_فورمات_ديكومبوسيتيون_برومبت": "aevyra_origin.prompts.format_decomposition_prompt",
    "ايفيرا_وريجين_برومبتس_فورمات_كريتيك_برومبت": "aevyra_origin.prompts.format_critic_prompt",
    "ايفيرا_وريجين_بيبيلين_بيبيلين_خطأ": "aevyra_origin.pipeline.PipelineError",
    "ايفيرا_وريجين_بيبيلين_دياجنوس_بيبيلين": "aevyra_origin.pipeline.diagnose_pipeline",
    "ايفيرا_وريجين_جودجيس_افتراضي_ريسبونس_فروم_تراك": "aevyra_origin.judges.default_response_from_trace",
    "ايفيرا_وريجين_جودجيس_افتراضي_ميساجيس_فروم_تراك": "aevyra_origin.judges.default_messages_from_trace",
    "ايفيرا_وريجين_جودجيس_جودج_فروم_فيرديكت": "aevyra_origin.judges.judge_from_verdict",
    "ايفيرا_وريجين_ديكومبوسيتيون_ديكومبوسيتيون_خطأ": "aevyra_origin.decomposition.DecompositionError",
    "ايفيرا_وريجين_ديكومبوسيتيون_شغّل_ديكومبوسيتيون": "aevyra_origin.decomposition.run_decomposition",
    "ايفيرا_وريجين_شغّل_ستور_تشيكبوينت_حالة": "aevyra_origin.run_store.CheckpointState",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور": "aevyra_origin.run_store.DiagnoseStore",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور_جد_ينكومبليت_شغّل": "aevyra_origin.run_store.DiagnoseStore.find_incomplete_run",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور_جديد_شغّل": "aevyra_origin.run_store.DiagnoseStore.new_run",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور_جلب_شغّل": "aevyra_origin.run_store.DiagnoseStore.get_run",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور_قائمة_رونس": "aevyra_origin.run_store.DiagnoseStore.list_runs",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل": "aevyra_origin.run_store.DiagnoseRun",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_إعداد": "aevyra_origin.run_store.DiagnoseRun.config",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_حمّل_تشيكبوينت": "aevyra_origin.run_store.DiagnoseRun.load_checkpoint",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_حمّل_نتيجة": "aevyra_origin.run_store.DiagnoseRun.load_result",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_ساف_إعداد": "aevyra_origin.run_store.DiagnoseRun.save_config",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_ساف_تشيكبوينت": "aevyra_origin.run_store.DiagnoseRun.save_checkpoint",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_ساف_نتيجة": "aevyra_origin.run_store.DiagnoseRun.save_result",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_ستاتوس": "aevyra_origin.run_store.DiagnoseRun.status",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_سوماري_رو": "aevyra_origin.run_store.DiagnoseRun.summary_row",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_هل_كومبليت": "aevyra_origin.run_store.DiagnoseRun.is_complete",
    "ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_هل_ينتيروبتيد": "aevyra_origin.run_store.DiagnoseRun.is_interrupted",
    "ايفيرا_وريجين_كريتيك_شغّل_كريتيك": "aevyra_origin.critic.run_critic",
    "ايفيرا_وريجين_كريتيك_كريتيك_خطأ": "aevyra_origin.critic.CriticError",
    "ايفيرا_وريجين_كلي_دياجنوس": "aevyra_origin.cli.diagnose",
    "ايفيرا_وريجين_كلي_رونس": "aevyra_origin.cli.runs",
    "ايفيرا_وريجين_كلي_مين": "aevyra_origin.cli.main",
    "ايفيرا_وريجين_كلي_مين_رد_نداء": "aevyra_origin.cli.main_callback",
    "ايفيرا_وريجين_لم_انثروبيك_لم": "aevyra_origin.llm.anthropic_llm",
    "ايفيرا_وريجين_لم_وبيني_لم": "aevyra_origin.llm.openai_llm",
    "ايفيرا_وريجين_نتيجة_اتريبوتيون": "aevyra_origin.result.Attribution",
    "ايفيرا_وريجين_نتيجة_اتريبوتيون_إلى_جسون": "aevyra_origin.result.Attribution.to_json",
    "ايفيرا_وريجين_نتيجة_اتريبوتيون_إلى_قاموس": "aevyra_origin.result.Attribution.to_dict",
    "ايفيرا_وريجين_نتيجة_اتريبوتيون_بريماري_كولبريتس": "aevyra_origin.result.Attribution.primary_culprits",
    "ايفيرا_وريجين_نتيجة_اتريبوتيون_توب_كولبريت": "aevyra_origin.result.Attribution.top_culprit",
    "ايفيرا_وريجين_نتيجة_اتريبوتيون_حسب_برومبت": "aevyra_origin.result.Attribution.by_prompt",
    "ايفيرا_وريجين_نتيجة_اتريبوتيون_ريندير": "aevyra_origin.result.Attribution.render",
    "ايفيرا_وريجين_نتيجة_اتريبوتيون_فروم_قاموس": "aevyra_origin.result.Attribution.from_dict",
    "ايفيرا_وريجين_نتيجة_برومبت_اتريبوتيون": "aevyra_origin.result.PromptAttribution",
    "ايفيرا_وريجين_نتيجة_برومبت_اتريبوتيون_إلى_قاموس": "aevyra_origin.result.PromptAttribution.to_dict",
    "ايفيرا_وريجين_نتيجة_نود_اتريبوتيون": "aevyra_origin.result.NodeAttribution",
    "ايفيرا_وريجين_نتيجة_نود_اتريبوتيون_إلى_قاموس": "aevyra_origin.result.NodeAttribution.to_dict",
    "ايفيرا_وريجين_نتيجة_نود_اتريبوتيون_فروم_قاموس": "aevyra_origin.result.NodeAttribution.from_dict",
}

AEVYRA_ORIGIN_CONSTS = {
    "ايفيرا_وريجين_برومبتس_ديكومبوسيتيون_برومبت": "aevyra_origin.prompts.DECOMPOSITION_PROMPT",
    "ايفيرا_وريجين_برومبتس_كريتيك_برومبت": "aevyra_origin.prompts.CRITIC_PROMPT",
}

IMPORT_MODULES = ['aevyra_origin', 'aevyra_origin.ablation', 'aevyra_origin.cli', 'aevyra_origin.critic', 'aevyra_origin.decomposition', 'aevyra_origin.diagnose', 'aevyra_origin.judges', 'aevyra_origin.llm', 'aevyra_origin.pipeline', 'aevyra_origin.prompts', 'aevyra_origin.result', 'aevyra_origin.run_store']
IMPORT_CHECK = r"(?<![\w.])(?:aevyra_origin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AEVYRA_ORIGIN_HELP = [
    "# aevyra_origin - مكتبة aevyra_origin للغة APL",
]

_AEVYRA_ORIGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aevyra_origin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AEVYRA_ORIGIN_CONSTS:
        return AEVYRA_ORIGIN_CONSTS[word]
    if word in AEVYRA_ORIGIN_FUNCS:
        return AEVYRA_ORIGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AEVYRA_ORIGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AEVYRA_ORIGIN_TOKEN.sub(_aevyra_origin_replace, text)

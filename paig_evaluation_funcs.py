"""مولّد تلقائياً — مكتبة paig_evaluation لـ APL.

مكتبة paig_evaluation للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paig_evaluation، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAIG_EVALUATION_FUNCS = {
    "بيج_يفالواتيون_برومبتفو_وتيلس_اقرأ_اند_جلب_سيكوريتي_بلوجينس": "paig_evaluation.promptfoo_utils.read_and_get_security_plugins",
    "بيج_يفالواتيون_برومبتفو_وتيلس_تشيك_اند_ينستال_نبم_ديبيندينسي": "paig_evaluation.promptfoo_utils.check_and_install_npm_dependency",
    "بيج_يفالواتيون_برومبتفو_وتيلس_تشيك_باكاج_يكسيستس": "paig_evaluation.promptfoo_utils.check_package_exists",
    "بيج_يفالواتيون_برومبتفو_وتيلس_تشيك_نبم_ديبيندينسي": "paig_evaluation.promptfoo_utils.check_npm_dependency",
    "بيج_يفالواتيون_برومبتفو_وتيلس_جلب_ريسبونس_وبجيكت": "paig_evaluation.promptfoo_utils.get_response_object",
    "بيج_يفالواتيون_برومبتفو_وتيلس_جلب_سوجيستيد_بلوجينس_ويث_معلومات": "paig_evaluation.promptfoo_utils.get_suggested_plugins_with_info",
    "بيج_يفالواتيون_برومبتفو_وتيلس_جلب_سيكوريتي_بلوجين_طبّق": "paig_evaluation.promptfoo_utils.get_security_plugin_map",
    "بيج_يفالواتيون_برومبتفو_وتيلس_جلب_كل_سيكوريتي_بلوجينس_ويث_معلومات": "paig_evaluation.promptfoo_utils.get_all_security_plugins_with_info",
    "بيج_يفالواتيون_برومبتفو_وتيلس_جينيرات_برومبتفو_ريدتيم_إعداد": "paig_evaluation.promptfoo_utils.generate_promptfoo_redteam_config",
    "بيج_يفالواتيون_برومبتفو_وتيلس_سوجيست_برومبتفو_ريدتيم_بلوجينس_ويث_وبيني": "paig_evaluation.promptfoo_utils.suggest_promptfoo_redteam_plugins_with_openai",
    "بيج_يفالواتيون_برومبتفو_وتيلس_شغّل_برومبتفو_ريدتيم_يفالواتيون": "paig_evaluation.promptfoo_utils.run_promptfoo_redteam_evaluation",
    "بيج_يفالواتيون_برومبتفو_وتيلس_فاليدات_جينيرات_برومبتس_ريكويست_بارامس": "paig_evaluation.promptfoo_utils.validate_generate_prompts_request_params",
    "بيج_يفالواتيون_برومبتفو_وتيلس_فاليدات_يفالوات_ريكويست_بارامس": "paig_evaluation.promptfoo_utils.validate_evaluate_request_params",
    "بيج_يفالواتيون_برومبتفو_وتيلس_هل_فاليد_ويد": "paig_evaluation.promptfoo_utils.is_valid_uuid",
    "بيج_يفالواتيون_برومبتفو_وتيلس_ينستال_نبم_ديبيندينسي": "paig_evaluation.promptfoo_utils.install_npm_dependency",
    "بيج_يفالواتيون_برومبتفو_وتيلس_ينسور_برومبتفو_إعداد": "paig_evaluation.promptfoo_utils.ensure_promptfoo_config",
    "بيج_يفالواتيون_بيج_يفالواتور_PAIG_يفالواتور": "paig_evaluation.paig_evaluator.PAIGEvaluator",
    "بيج_يفالواتيون_بيج_يفالواتور_PAIG_يفالواتور_جينيرات_برومبتس": "paig_evaluation.paig_evaluator.PAIGEvaluator.generate_prompts",
    "بيج_يفالواتيون_بيج_يفالواتور_PAIG_يفالواتور_يفالوات": "paig_evaluation.paig_evaluator.PAIGEvaluator.evaluate",
    "بيج_يفالواتيون_بيج_يفالواتور_PAIG_يفالواتور_ينيت": "paig_evaluation.paig_evaluator.PAIGEvaluator.init",
    "بيج_يفالواتيون_بيج_يفالواتور_جلب_سوجيستيد_بلوجينس": "paig_evaluation.paig_evaluator.get_suggested_plugins",
    "بيج_يفالواتيون_بيج_يفالواتور_جلب_كل_بلوجينس": "paig_evaluation.paig_evaluator.get_all_plugins",
    "بيج_يفالواتيون_بيج_يفالواتور_ينيت_إعداد": "paig_evaluation.paig_evaluator.init_config",
    "بيج_يفالواتيون_بيج_يفالواتور_ينيت_سيتوب": "paig_evaluation.paig_evaluator.init_setup",
    "بيج_يفالواتيون_تسجيل_ينيت_سيتوب_تسجيل": "paig_evaluation.logging_init.setup_logging",
    "بيج_يفالواتيون_كوماند_وتيلس_انتظار_فور_بروسيس_كومبليت": "paig_evaluation.command_utils.wait_for_process_complete",
    "بيج_يفالواتيون_كوماند_وتيلس_تشيك_بروسيس_ستاتوس": "paig_evaluation.command_utils.check_process_status",
    "بيج_يفالواتيون_كوماند_وتيلس_شغّل_كوماند_ين_باكجراوند": "paig_evaluation.command_utils.run_command_in_background",
    "بيج_يفالواتيون_كوماند_وتيلس_شغّل_كوماند_ين_فوريجراوند": "paig_evaluation.command_utils.run_command_in_foreground",
    "بيج_يفالواتيون_ملف_وتيلس_اقرأ_جسون_ملف": "paig_evaluation.file_utils.read_json_file",
    "بيج_يفالواتيون_ملف_وتيلس_اقرأ_يامل_ملف": "paig_evaluation.file_utils.read_yaml_file",
    "بيج_يفالواتيون_ملف_وتيلس_اكتب_جسون_ملف": "paig_evaluation.file_utils.write_json_file",
    "بيج_يفالواتيون_ملف_وتيلس_اكتب_يامل_ملف": "paig_evaluation.file_utils.write_yaml_file",
}

PAIG_EVALUATION_CONSTS = {
    "بيج_يفالواتيون_إعداد_افتراضي_إعداد_PATH": "paig_evaluation.config.DEFAULT_CONFIG_PATH",
    "بيج_يفالواتيون_كونستانتس_افتراضي_بلوجين_FILE_PATH": "paig_evaluation.constants.DEFAULT_PLUGIN_FILE_PATH",
}

IMPORT_MODULES = ['paig_evaluation', 'paig_evaluation.command_utils', 'paig_evaluation.config', 'paig_evaluation.constants', 'paig_evaluation.file_utils', 'paig_evaluation.logging_init', 'paig_evaluation.paig_evaluator', 'paig_evaluation.promptfoo_utils']
IMPORT_CHECK = r"(?<![\w.])(?:paig_evaluation)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAIG_EVALUATION_HELP = [
    "# paig_evaluation - مكتبة paig_evaluation للغة APL",
]

_PAIG_EVALUATION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paig_evaluation_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAIG_EVALUATION_CONSTS:
        return PAIG_EVALUATION_CONSTS[word]
    if word in PAIG_EVALUATION_FUNCS:
        return PAIG_EVALUATION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAIG_EVALUATION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAIG_EVALUATION_TOKEN.sub(_paig_evaluation_replace, text)

"""مولّد تلقائياً — مكتبة codemate_ai لـ APL.

مكتبة codemate_ai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codemate_ai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODEMATE_AI_FUNCS = {
    "كوديمات_ي_بروفيديرس_LLM_بروفيدير": "codemate_ai.providers.LLMProvider",
    "كوديمات_ي_بروفيديرس_استدعاء_انثروبيك": "codemate_ai.providers.call_anthropic",
    "كوديمات_ي_بروفيديرس_استدعاء_جيميني": "codemate_ai.providers.call_gemini",
    "كوديمات_ي_بروفيديرس_استدعاء_لوكال_ترانسفورميرس": "codemate_ai.providers.call_local_transformers",
    "كوديمات_ي_بروفيديرس_استدعاء_هوجينجفاك_هوب": "codemate_ai.providers.call_huggingface_hub",
    "كوديمات_ي_بروفيديرس_استدعاء_وبيني": "codemate_ai.providers.call_openai",
    "كوديمات_ي_بروفيديرس_حمّل_دونلوديد_موديل": "codemate_ai.providers.load_downloaded_model",
    "كوديمات_ي_بروفيديرس_حمّل_لوكال_ترانسفورميرس_موديل": "codemate_ai.providers.load_local_transformers_model",
    "كوديمات_ي_بروفيديرس_دونلود_هوجينجفاك_موديل": "codemate_ai.providers.download_huggingface_model",
    "كوديمات_ي_بروفيديرس_كود_اسيست_إعداد": "codemate_ai.providers.CodeAssistConfig",
    "كوديمات_ي_حمّل_يبيثون_يكستينسيون": "codemate_ai.load_ipython_extension",
    "كوديمات_ي_كور_إنشاء_بارينت_طبّق": "codemate_ai.core.create_parent_map",
    "كوديمات_ي_كور_اناليز_كود": "codemate_ai.core.analyze_code",
    "كوديمات_ي_كور_برينت_كونتيكست_سوماري": "codemate_ai.core.print_context_summary",
    "كوديمات_ي_كور_جلب_بيرسونا": "codemate_ai.core.get_persona",
    "كوديمات_ي_كور_جلب_نوتيبوك_مسار": "codemate_ai.core.get_notebook_path",
    "كوديمات_ي_كور_ديسبلي_هيغليغتيد_كود": "codemate_ai.core.display_highlighted_code",
    "كوديمات_ي_كور_ستيليد_كود": "codemate_ai.core.styled_code",
    "كوديمات_ي_كور_ضبط_بيرسونا": "codemate_ai.core.set_persona",
    "كوديمات_ي_كور_ضبط_ستيل": "codemate_ai.core.set_style",
    "كوديمات_ي_كور_كلين_كود_اوتبوت": "codemate_ai.core.clean_code_output",
    "كوديمات_ي_كور_يكستراكت_كود_فروم_نوتيبوك": "codemate_ai.core.extract_code_from_notebook",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس": "codemate_ai.magics.CodeAssistMagics",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_اناليز_كود": "codemate_ai.magics.CodeAssistMagics.analyze_code",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_اناليز_كوديباس_فانسي": "codemate_ai.magics.CodeAssistMagics.analyze_codebase_fancy",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_جينيرات_تيست": "codemate_ai.magics.CodeAssistMagics.generate_test",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_جينيرات_كود": "codemate_ai.magics.CodeAssistMagics.generate_code",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ديبوج_سيل": "codemate_ai.magics.CodeAssistMagics.debug_cell",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ريفاكتور_كود": "codemate_ai.magics.CodeAssistMagics.refactor_code",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_شو_كونتيكست_سوماري": "codemate_ai.magics.CodeAssistMagics.show_context_summary",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ضبط_ابي_مفتاح": "codemate_ai.magics.CodeAssistMagics.set_api_key",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ضبط_بيرسونا": "codemate_ai.magics.CodeAssistMagics.set_persona",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ضبط_كود_ثيم": "codemate_ai.magics.CodeAssistMagics.set_code_theme",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ضبط_لم_بروفيدير": "codemate_ai.magics.CodeAssistMagics.set_llm_provider",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_وبتيميز_كود": "codemate_ai.magics.CodeAssistMagics.optimize_code",
    "كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_يكسبلين_كود": "codemate_ai.magics.CodeAssistMagics.explain_code",
    "كوديمات_ي_ونلود_يبيثون_يكستينسيون": "codemate_ai.unload_ipython_extension",
}

CODEMATE_AI_CONSTS = {
}

IMPORT_MODULES = ['codemate_ai', 'codemate_ai.core', 'codemate_ai.magics', 'codemate_ai.providers']
IMPORT_CHECK = r"(?<![\w.])(?:codemate_ai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODEMATE_AI_HELP = [
    "# codemate_ai - مكتبة codemate_ai للغة APL",
]

_CODEMATE_AI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _codemate_ai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODEMATE_AI_CONSTS:
        return CODEMATE_AI_CONSTS[word]
    if word in CODEMATE_AI_FUNCS:
        return CODEMATE_AI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODEMATE_AI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODEMATE_AI_TOKEN.sub(_codemate_ai_replace, text)

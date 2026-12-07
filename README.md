# مكتبة codemate_ai للغة APL

مكتبة codemate_ai للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `codemate_ai`.

## التثبيت

```
عمار مكتبة تحميل codemate_ai
```

أو من داخل مشروعك:

```apl
استورد codemate_ai
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `codemate_ai`، فلازم تكون متسطبة:

```
pip install codemate_ai
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 37، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوديمات_ي_بروفيديرس_LLM_بروفيدير` | `codemate_ai.providers.LLMProvider` | دالة |
| `كوديمات_ي_بروفيديرس_استدعاء_انثروبيك` | `codemate_ai.providers.call_anthropic` | دالة |
| `كوديمات_ي_بروفيديرس_استدعاء_جيميني` | `codemate_ai.providers.call_gemini` | دالة |
| `كوديمات_ي_بروفيديرس_استدعاء_لوكال_ترانسفورميرس` | `codemate_ai.providers.call_local_transformers` | دالة |
| `كوديمات_ي_بروفيديرس_استدعاء_هوجينجفاك_هوب` | `codemate_ai.providers.call_huggingface_hub` | دالة |
| `كوديمات_ي_بروفيديرس_استدعاء_وبيني` | `codemate_ai.providers.call_openai` | دالة |
| `كوديمات_ي_بروفيديرس_حمّل_دونلوديد_موديل` | `codemate_ai.providers.load_downloaded_model` | دالة |
| `كوديمات_ي_بروفيديرس_حمّل_لوكال_ترانسفورميرس_موديل` | `codemate_ai.providers.load_local_transformers_model` | دالة |
| `كوديمات_ي_بروفيديرس_دونلود_هوجينجفاك_موديل` | `codemate_ai.providers.download_huggingface_model` | دالة |
| `كوديمات_ي_بروفيديرس_كود_اسيست_إعداد` | `codemate_ai.providers.CodeAssistConfig` | دالة |
| `كوديمات_ي_حمّل_يبيثون_يكستينسيون` | `codemate_ai.load_ipython_extension` | دالة |
| `كوديمات_ي_كور_إنشاء_بارينت_طبّق` | `codemate_ai.core.create_parent_map` | دالة |
| `كوديمات_ي_كور_اناليز_كود` | `codemate_ai.core.analyze_code` | دالة |
| `كوديمات_ي_كور_برينت_كونتيكست_سوماري` | `codemate_ai.core.print_context_summary` | دالة |
| `كوديمات_ي_كور_جلب_بيرسونا` | `codemate_ai.core.get_persona` | دالة |
| `كوديمات_ي_كور_جلب_نوتيبوك_مسار` | `codemate_ai.core.get_notebook_path` | دالة |
| `كوديمات_ي_كور_ديسبلي_هيغليغتيد_كود` | `codemate_ai.core.display_highlighted_code` | دالة |
| `كوديمات_ي_كور_ستيليد_كود` | `codemate_ai.core.styled_code` | دالة |
| `كوديمات_ي_كور_ضبط_بيرسونا` | `codemate_ai.core.set_persona` | دالة |
| `كوديمات_ي_كور_ضبط_ستيل` | `codemate_ai.core.set_style` | دالة |
| `كوديمات_ي_كور_كلين_كود_اوتبوت` | `codemate_ai.core.clean_code_output` | دالة |
| `كوديمات_ي_كور_يكستراكت_كود_فروم_نوتيبوك` | `codemate_ai.core.extract_code_from_notebook` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس` | `codemate_ai.magics.CodeAssistMagics` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_اناليز_كود` | `codemate_ai.magics.CodeAssistMagics.analyze_code` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_اناليز_كوديباس_فانسي` | `codemate_ai.magics.CodeAssistMagics.analyze_codebase_fancy` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_جينيرات_تيست` | `codemate_ai.magics.CodeAssistMagics.generate_test` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_جينيرات_كود` | `codemate_ai.magics.CodeAssistMagics.generate_code` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ديبوج_سيل` | `codemate_ai.magics.CodeAssistMagics.debug_cell` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ريفاكتور_كود` | `codemate_ai.magics.CodeAssistMagics.refactor_code` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_شو_كونتيكست_سوماري` | `codemate_ai.magics.CodeAssistMagics.show_context_summary` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ضبط_ابي_مفتاح` | `codemate_ai.magics.CodeAssistMagics.set_api_key` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ضبط_بيرسونا` | `codemate_ai.magics.CodeAssistMagics.set_persona` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ضبط_كود_ثيم` | `codemate_ai.magics.CodeAssistMagics.set_code_theme` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_ضبط_لم_بروفيدير` | `codemate_ai.magics.CodeAssistMagics.set_llm_provider` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_وبتيميز_كود` | `codemate_ai.magics.CodeAssistMagics.optimize_code` | دالة |
| `كوديمات_ي_ماجيكس_كود_اسيست_ماجيكس_يكسبلين_كود` | `codemate_ai.magics.CodeAssistMagics.explain_code` | دالة |
| `كوديمات_ي_ونلود_يبيثون_يكستينسيون` | `codemate_ai.unload_ipython_extension` | دالة |

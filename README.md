# مكتبة paig_evaluation للغة APL

مكتبة paig_evaluation للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `paig_evaluation`.

## التثبيت

```
عمار مكتبة تحميل paig_evaluation
```

أو من داخل مشروعك:

```apl
استورد paig_evaluation
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `paig_evaluation`، فلازم تكون متسطبة:

```
pip install paig-evaluation
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 33، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيج_يفالواتيون_برومبتفو_وتيلس_اقرأ_اند_جلب_سيكوريتي_بلوجينس` | `paig_evaluation.promptfoo_utils.read_and_get_security_plugins` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_تشيك_اند_ينستال_نبم_ديبيندينسي` | `paig_evaluation.promptfoo_utils.check_and_install_npm_dependency` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_تشيك_باكاج_يكسيستس` | `paig_evaluation.promptfoo_utils.check_package_exists` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_تشيك_نبم_ديبيندينسي` | `paig_evaluation.promptfoo_utils.check_npm_dependency` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_جلب_ريسبونس_وبجيكت` | `paig_evaluation.promptfoo_utils.get_response_object` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_جلب_سوجيستيد_بلوجينس_ويث_معلومات` | `paig_evaluation.promptfoo_utils.get_suggested_plugins_with_info` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_جلب_سيكوريتي_بلوجين_طبّق` | `paig_evaluation.promptfoo_utils.get_security_plugin_map` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_جلب_كل_سيكوريتي_بلوجينس_ويث_معلومات` | `paig_evaluation.promptfoo_utils.get_all_security_plugins_with_info` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_جينيرات_برومبتفو_ريدتيم_إعداد` | `paig_evaluation.promptfoo_utils.generate_promptfoo_redteam_config` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_سوجيست_برومبتفو_ريدتيم_بلوجينس_ويث_وبيني` | `paig_evaluation.promptfoo_utils.suggest_promptfoo_redteam_plugins_with_openai` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_شغّل_برومبتفو_ريدتيم_يفالواتيون` | `paig_evaluation.promptfoo_utils.run_promptfoo_redteam_evaluation` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_فاليدات_جينيرات_برومبتس_ريكويست_بارامس` | `paig_evaluation.promptfoo_utils.validate_generate_prompts_request_params` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_فاليدات_يفالوات_ريكويست_بارامس` | `paig_evaluation.promptfoo_utils.validate_evaluate_request_params` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_هل_فاليد_ويد` | `paig_evaluation.promptfoo_utils.is_valid_uuid` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_ينستال_نبم_ديبيندينسي` | `paig_evaluation.promptfoo_utils.install_npm_dependency` | دالة |
| `بيج_يفالواتيون_برومبتفو_وتيلس_ينسور_برومبتفو_إعداد` | `paig_evaluation.promptfoo_utils.ensure_promptfoo_config` | دالة |
| `بيج_يفالواتيون_بيج_يفالواتور_PAIG_يفالواتور` | `paig_evaluation.paig_evaluator.PAIGEvaluator` | دالة |
| `بيج_يفالواتيون_بيج_يفالواتور_PAIG_يفالواتور_جينيرات_برومبتس` | `paig_evaluation.paig_evaluator.PAIGEvaluator.generate_prompts` | دالة |
| `بيج_يفالواتيون_بيج_يفالواتور_PAIG_يفالواتور_يفالوات` | `paig_evaluation.paig_evaluator.PAIGEvaluator.evaluate` | دالة |
| `بيج_يفالواتيون_بيج_يفالواتور_PAIG_يفالواتور_ينيت` | `paig_evaluation.paig_evaluator.PAIGEvaluator.init` | دالة |
| `بيج_يفالواتيون_بيج_يفالواتور_جلب_سوجيستيد_بلوجينس` | `paig_evaluation.paig_evaluator.get_suggested_plugins` | دالة |
| `بيج_يفالواتيون_بيج_يفالواتور_جلب_كل_بلوجينس` | `paig_evaluation.paig_evaluator.get_all_plugins` | دالة |
| `بيج_يفالواتيون_بيج_يفالواتور_ينيت_إعداد` | `paig_evaluation.paig_evaluator.init_config` | دالة |
| `بيج_يفالواتيون_بيج_يفالواتور_ينيت_سيتوب` | `paig_evaluation.paig_evaluator.init_setup` | دالة |
| `بيج_يفالواتيون_تسجيل_ينيت_سيتوب_تسجيل` | `paig_evaluation.logging_init.setup_logging` | دالة |
| `بيج_يفالواتيون_كوماند_وتيلس_انتظار_فور_بروسيس_كومبليت` | `paig_evaluation.command_utils.wait_for_process_complete` | دالة |
| `بيج_يفالواتيون_كوماند_وتيلس_تشيك_بروسيس_ستاتوس` | `paig_evaluation.command_utils.check_process_status` | دالة |
| `بيج_يفالواتيون_كوماند_وتيلس_شغّل_كوماند_ين_باكجراوند` | `paig_evaluation.command_utils.run_command_in_background` | دالة |
| `بيج_يفالواتيون_كوماند_وتيلس_شغّل_كوماند_ين_فوريجراوند` | `paig_evaluation.command_utils.run_command_in_foreground` | دالة |
| `بيج_يفالواتيون_ملف_وتيلس_اقرأ_جسون_ملف` | `paig_evaluation.file_utils.read_json_file` | دالة |
| `بيج_يفالواتيون_ملف_وتيلس_اقرأ_يامل_ملف` | `paig_evaluation.file_utils.read_yaml_file` | دالة |
| `بيج_يفالواتيون_ملف_وتيلس_اكتب_جسون_ملف` | `paig_evaluation.file_utils.write_json_file` | دالة |
| `بيج_يفالواتيون_ملف_وتيلس_اكتب_يامل_ملف` | `paig_evaluation.file_utils.write_yaml_file` | دالة |
| `بيج_يفالواتيون_إعداد_افتراضي_إعداد_PATH` | `paig_evaluation.config.DEFAULT_CONFIG_PATH` | ثابت |
| `بيج_يفالواتيون_كونستانتس_افتراضي_بلوجين_FILE_PATH` | `paig_evaluation.constants.DEFAULT_PLUGIN_FILE_PATH` | ثابت |

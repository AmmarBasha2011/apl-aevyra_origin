Last updated: 2026-12-24

# مكتبة aevyra_origin للغة APL

مكتبة aevyra_origin للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aevyra_origin`.

## التثبيت

```
عمار مكتبة تحميل aevyra_origin
```

أو من داخل مشروعك:

```apl
استورد aevyra_origin
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aevyra_origin`، فلازم تكون متسطبة:

```
pip install aevyra-origin
```

## الكلمات اللي بتضيفها

**51 عنصراً عربياً** (الدوال: 49، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ايفيرا_وريجين_ابلاتيون_ابلاتيون_خطأ` | `aevyra_origin.ablation.AblationError` | دالة |
| `ايفيرا_وريجين_ابلاتيون_شغّل_ابلاتيون` | `aevyra_origin.ablation.run_ablation` | دالة |
| `ايفيرا_وريجين_برومبتس_فورمات_ديكومبوسيتيون_برومبت` | `aevyra_origin.prompts.format_decomposition_prompt` | دالة |
| `ايفيرا_وريجين_برومبتس_فورمات_كريتيك_برومبت` | `aevyra_origin.prompts.format_critic_prompt` | دالة |
| `ايفيرا_وريجين_بيبيلين_بيبيلين_خطأ` | `aevyra_origin.pipeline.PipelineError` | دالة |
| `ايفيرا_وريجين_بيبيلين_دياجنوس_بيبيلين` | `aevyra_origin.pipeline.diagnose_pipeline` | دالة |
| `ايفيرا_وريجين_جودجيس_افتراضي_ريسبونس_فروم_تراك` | `aevyra_origin.judges.default_response_from_trace` | دالة |
| `ايفيرا_وريجين_جودجيس_افتراضي_ميساجيس_فروم_تراك` | `aevyra_origin.judges.default_messages_from_trace` | دالة |
| `ايفيرا_وريجين_جودجيس_جودج_فروم_فيرديكت` | `aevyra_origin.judges.judge_from_verdict` | دالة |
| `ايفيرا_وريجين_ديكومبوسيتيون_ديكومبوسيتيون_خطأ` | `aevyra_origin.decomposition.DecompositionError` | دالة |
| `ايفيرا_وريجين_ديكومبوسيتيون_شغّل_ديكومبوسيتيون` | `aevyra_origin.decomposition.run_decomposition` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_تشيكبوينت_حالة` | `aevyra_origin.run_store.CheckpointState` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور` | `aevyra_origin.run_store.DiagnoseStore` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور_جد_ينكومبليت_شغّل` | `aevyra_origin.run_store.DiagnoseStore.find_incomplete_run` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور_جديد_شغّل` | `aevyra_origin.run_store.DiagnoseStore.new_run` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور_جلب_شغّل` | `aevyra_origin.run_store.DiagnoseStore.get_run` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_ستور_قائمة_رونس` | `aevyra_origin.run_store.DiagnoseStore.list_runs` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل` | `aevyra_origin.run_store.DiagnoseRun` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_إعداد` | `aevyra_origin.run_store.DiagnoseRun.config` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_حمّل_تشيكبوينت` | `aevyra_origin.run_store.DiagnoseRun.load_checkpoint` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_حمّل_نتيجة` | `aevyra_origin.run_store.DiagnoseRun.load_result` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_ساف_إعداد` | `aevyra_origin.run_store.DiagnoseRun.save_config` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_ساف_تشيكبوينت` | `aevyra_origin.run_store.DiagnoseRun.save_checkpoint` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_ساف_نتيجة` | `aevyra_origin.run_store.DiagnoseRun.save_result` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_ستاتوس` | `aevyra_origin.run_store.DiagnoseRun.status` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_سوماري_رو` | `aevyra_origin.run_store.DiagnoseRun.summary_row` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_هل_كومبليت` | `aevyra_origin.run_store.DiagnoseRun.is_complete` | دالة |
| `ايفيرا_وريجين_شغّل_ستور_دياجنوس_شغّل_هل_ينتيروبتيد` | `aevyra_origin.run_store.DiagnoseRun.is_interrupted` | دالة |
| `ايفيرا_وريجين_كريتيك_شغّل_كريتيك` | `aevyra_origin.critic.run_critic` | دالة |
| `ايفيرا_وريجين_كريتيك_كريتيك_خطأ` | `aevyra_origin.critic.CriticError` | دالة |
| `ايفيرا_وريجين_كلي_دياجنوس` | `aevyra_origin.cli.diagnose` | دالة |
| `ايفيرا_وريجين_كلي_رونس` | `aevyra_origin.cli.runs` | دالة |
| `ايفيرا_وريجين_كلي_مين` | `aevyra_origin.cli.main` | دالة |
| `ايفيرا_وريجين_كلي_مين_رد_نداء` | `aevyra_origin.cli.main_callback` | دالة |
| `ايفيرا_وريجين_لم_انثروبيك_لم` | `aevyra_origin.llm.anthropic_llm` | دالة |
| `ايفيرا_وريجين_لم_وبيني_لم` | `aevyra_origin.llm.openai_llm` | دالة |
| `ايفيرا_وريجين_نتيجة_اتريبوتيون` | `aevyra_origin.result.Attribution` | دالة |
| `ايفيرا_وريجين_نتيجة_اتريبوتيون_إلى_جسون` | `aevyra_origin.result.Attribution.to_json` | دالة |
| `ايفيرا_وريجين_نتيجة_اتريبوتيون_إلى_قاموس` | `aevyra_origin.result.Attribution.to_dict` | دالة |
| `ايفيرا_وريجين_نتيجة_اتريبوتيون_بريماري_كولبريتس` | `aevyra_origin.result.Attribution.primary_culprits` | دالة |
| `ايفيرا_وريجين_نتيجة_اتريبوتيون_توب_كولبريت` | `aevyra_origin.result.Attribution.top_culprit` | دالة |
| `ايفيرا_وريجين_نتيجة_اتريبوتيون_حسب_برومبت` | `aevyra_origin.result.Attribution.by_prompt` | دالة |
| `ايفيرا_وريجين_نتيجة_اتريبوتيون_ريندير` | `aevyra_origin.result.Attribution.render` | دالة |
| `ايفيرا_وريجين_نتيجة_اتريبوتيون_فروم_قاموس` | `aevyra_origin.result.Attribution.from_dict` | دالة |
| `ايفيرا_وريجين_نتيجة_برومبت_اتريبوتيون` | `aevyra_origin.result.PromptAttribution` | دالة |
| `ايفيرا_وريجين_نتيجة_برومبت_اتريبوتيون_إلى_قاموس` | `aevyra_origin.result.PromptAttribution.to_dict` | دالة |
| `ايفيرا_وريجين_نتيجة_نود_اتريبوتيون` | `aevyra_origin.result.NodeAttribution` | دالة |
| `ايفيرا_وريجين_نتيجة_نود_اتريبوتيون_إلى_قاموس` | `aevyra_origin.result.NodeAttribution.to_dict` | دالة |
| `ايفيرا_وريجين_نتيجة_نود_اتريبوتيون_فروم_قاموس` | `aevyra_origin.result.NodeAttribution.from_dict` | دالة |
| `ايفيرا_وريجين_برومبتس_ديكومبوسيتيون_برومبت` | `aevyra_origin.prompts.DECOMPOSITION_PROMPT` | ثابت |
| `ايفيرا_وريجين_برومبتس_كريتيك_برومبت` | `aevyra_origin.prompts.CRITIC_PROMPT` | ثابت |

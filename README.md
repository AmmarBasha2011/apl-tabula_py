# مكتبة tabula_py للغة APL

مكتبة tabula للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tabula`.

## التثبيت

```
عمار مكتبة تحميل tabula_py
```

أو من داخل مشروعك:

```apl
استورد tabula
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tabula`، فلازم تكون متسطبة:

```
pip install tabula-py
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 20، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تابولا_باكيند_تابولا_فم` | `tabula.backend.TabulaVm` | دالة |
| `تابولا_باكيند_تابولا_فم_استدعاء_تابولا_جافا` | `tabula.backend.TabulaVm.call_tabula_java` | دالة |
| `تابولا_باكيند_جار_مسار` | `tabula.backend.jar_path` | دالة |
| `تابولا_باكيند_سوبروسيس_تابولا` | `tabula.backend.SubprocessTabula` | دالة |
| `تابولا_باكيند_سوبروسيس_تابولا_استدعاء_تابولا_جافا` | `tabula.backend.SubprocessTabula.call_tabula_java` | دالة |
| `تابولا_باكيند_سوبروسيس_تابولا_حدّث_ينكودينج` | `tabula.backend.SubprocessTabula.update_encoding` | دالة |
| `تابولا_تيمبلات_حمّل_تيمبلات` | `tabula.template.load_template` | دالة |
| `تابولا_ملف_وتيل_لوكاليز_ملف` | `tabula.file_util.localize_file` | دالة |
| `تابولا_ملف_وتيل_هل_ملف_ليك` | `tabula.file_util.is_file_like` | دالة |
| `تابولا_وتيل_تابولا_خيار` | `tabula.util.TabulaOption` | دالة |
| `تابولا_وتيل_تابولا_خيار_بويلد_خيار_قائمة` | `tabula.util.TabulaOption.build_option_list` | دالة |
| `تابولا_وتيل_تابولا_خيار_ميرج` | `tabula.util.TabulaOption.merge` | دالة |
| `تابولا_وتيل_جافا_فيرسيون` | `tabula.util.java_version` | دالة |
| `تابولا_وتيل_ينفيرونمينت_معلومات` | `tabula.util.environment_info` | دالة |
| `تابولا_يرورس_CSV_بارس_خطأ` | `tabula.errors.CSVParseError` | دالة |
| `تابولا_يرورس_جافا_نوت_فاوند_خطأ` | `tabula.errors.JavaNotFoundError` | دالة |
| `تابولا_يو_اقرأ_بدف` | `tabula.io.read_pdf` | دالة |
| `تابولا_يو_اقرأ_بدف_ويث_تيمبلات` | `tabula.io.read_pdf_with_template` | دالة |
| `تابولا_يو_كونفيرت_ينتو` | `tabula.io.convert_into` | دالة |
| `تابولا_يو_كونفيرت_ينتو_حسب_باتش` | `tabula.io.convert_into_by_batch` | دالة |
| `تابولا_باكيند_JAR_DIR` | `tabula.backend.JAR_DIR` | ثابت |
| `تابولا_باكيند_JAR_NAME` | `tabula.backend.JAR_NAME` | ثابت |
| `تابولا_باكيند_JAVA_NOT_FOUND_ERROR` | `tabula.backend.JAVA_NOT_FOUND_ERROR` | ثابت |
| `تابولا_باكيند_تابولا_JAVA_فيرسيون` | `tabula.backend.TABULA_JAVA_VERSION` | ثابت |
| `تابولا_ملف_وتيل_MAX_FILE_SIZE` | `tabula.file_util.MAX_FILE_SIZE` | ثابت |

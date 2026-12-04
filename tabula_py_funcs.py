"""مولّد تلقائياً — مكتبة tabula_py لـ APL.

مكتبة tabula للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tabula، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TABULA_PY_FUNCS = {
    "تابولا_باكيند_تابولا_فم": "tabula.backend.TabulaVm",
    "تابولا_باكيند_تابولا_فم_استدعاء_تابولا_جافا": "tabula.backend.TabulaVm.call_tabula_java",
    "تابولا_باكيند_جار_مسار": "tabula.backend.jar_path",
    "تابولا_باكيند_سوبروسيس_تابولا": "tabula.backend.SubprocessTabula",
    "تابولا_باكيند_سوبروسيس_تابولا_استدعاء_تابولا_جافا": "tabula.backend.SubprocessTabula.call_tabula_java",
    "تابولا_باكيند_سوبروسيس_تابولا_حدّث_ينكودينج": "tabula.backend.SubprocessTabula.update_encoding",
    "تابولا_تيمبلات_حمّل_تيمبلات": "tabula.template.load_template",
    "تابولا_ملف_وتيل_لوكاليز_ملف": "tabula.file_util.localize_file",
    "تابولا_ملف_وتيل_هل_ملف_ليك": "tabula.file_util.is_file_like",
    "تابولا_وتيل_تابولا_خيار": "tabula.util.TabulaOption",
    "تابولا_وتيل_تابولا_خيار_بويلد_خيار_قائمة": "tabula.util.TabulaOption.build_option_list",
    "تابولا_وتيل_تابولا_خيار_ميرج": "tabula.util.TabulaOption.merge",
    "تابولا_وتيل_جافا_فيرسيون": "tabula.util.java_version",
    "تابولا_وتيل_ينفيرونمينت_معلومات": "tabula.util.environment_info",
    "تابولا_يرورس_CSV_بارس_خطأ": "tabula.errors.CSVParseError",
    "تابولا_يرورس_جافا_نوت_فاوند_خطأ": "tabula.errors.JavaNotFoundError",
    "تابولا_يو_اقرأ_بدف": "tabula.io.read_pdf",
    "تابولا_يو_اقرأ_بدف_ويث_تيمبلات": "tabula.io.read_pdf_with_template",
    "تابولا_يو_كونفيرت_ينتو": "tabula.io.convert_into",
    "تابولا_يو_كونفيرت_ينتو_حسب_باتش": "tabula.io.convert_into_by_batch",
}

TABULA_PY_CONSTS = {
    "تابولا_باكيند_JAR_DIR": "tabula.backend.JAR_DIR",
    "تابولا_باكيند_JAR_NAME": "tabula.backend.JAR_NAME",
    "تابولا_باكيند_JAVA_NOT_FOUND_ERROR": "tabula.backend.JAVA_NOT_FOUND_ERROR",
    "تابولا_باكيند_تابولا_JAVA_فيرسيون": "tabula.backend.TABULA_JAVA_VERSION",
    "تابولا_ملف_وتيل_MAX_FILE_SIZE": "tabula.file_util.MAX_FILE_SIZE",
}

IMPORT_MODULES = ['tabula', 'tabula.backend', 'tabula.errors', 'tabula.file_util', 'tabula.io', 'tabula.template', 'tabula.util']
IMPORT_CHECK = r"(?<![\w.])(?:tabula)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TABULA_PY_HELP = [
    "# tabula_py - مكتبة tabula للغة APL",
]

_TABULA_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tabula_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TABULA_PY_CONSTS:
        return TABULA_PY_CONSTS[word]
    if word in TABULA_PY_FUNCS:
        return TABULA_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TABULA_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TABULA_PY_TOKEN.sub(_tabula_py_replace, text)

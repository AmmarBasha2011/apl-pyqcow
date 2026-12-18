"""مولّد تلقائياً — مكتبة pyqcow لـ APL.

مكتبة pyqcow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyqcow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYQCOW_FUNCS = {
    "باي_كيو_كو_افتح": "pyqcow.open",
    "باي_كيو_كو_افتح_ملف_وبجيكت": "pyqcow.open_file_object",
    "باي_كيو_كو_تشيك_ملف_سيجناتور": "pyqcow.check_file_signature",
    "باي_كيو_كو_تشيك_ملف_سيجناتور_ملف_وبجيكت": "pyqcow.check_file_signature_file_object",
    "باي_كيو_كو_جلب_فيرسيون": "pyqcow.get_version",
    "باي_كيو_كو_ملف": "pyqcow.file",
    "باي_كيو_كو_ملف_أغلق": "pyqcow.file.close",
    "باي_كيو_كو_ملف_ابحث": "pyqcow.file.seek",
    "باي_كيو_كو_ملف_ابحث_وفسيت": "pyqcow.file.seek_offset",
    "باي_كيو_كو_ملف_افتح": "pyqcow.file.open",
    "باي_كيو_كو_ملف_افتح_ملف_وبجيكت": "pyqcow.file.open_file_object",
    "باي_كيو_كو_ملف_اقرأ": "pyqcow.file.read",
    "باي_كيو_كو_ملف_اقرأ_بوفير": "pyqcow.file.read_buffer",
    "باي_كيو_كو_ملف_اقرأ_بوفير_عند_وفسيت": "pyqcow.file.read_buffer_at_offset",
    "باي_كيو_كو_ملف_تيل": "pyqcow.file.tell",
    "باي_كيو_كو_ملف_جلب_باكينج_فيلينام": "pyqcow.file.get_backing_filename",
    "باي_كيو_كو_ملف_جلب_ميديا_حجم": "pyqcow.file.get_media_size",
    "باي_كيو_كو_ملف_جلب_وفسيت": "pyqcow.file.get_offset",
    "باي_كيو_كو_ملف_سيجنال_ابورت": "pyqcow.file.signal_abort",
    "باي_كيو_كو_ملف_ضبط_بارينت": "pyqcow.file.set_parent",
    "باي_كيو_كو_ملف_ضبط_باسورد": "pyqcow.file.set_password",
    "باي_كيو_كو_ملف_هل_لوكيد": "pyqcow.file.is_locked",
    "باي_كيو_كو_ينكريبتيون_أنواع": "pyqcow.encryption_types",
}

PYQCOW_CONSTS = {
    "باي_كيو_كو_ينكريبتيون_أنواع_AES_128_CBC": "pyqcow.encryption_types.AES_128_CBC",
    "باي_كيو_كو_ينكريبتيون_أنواع_NONE": "pyqcow.encryption_types.NONE",
}

IMPORT_MODULES = ['pyqcow']
IMPORT_CHECK = r"(?<![\w.])(?:pyqcow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYQCOW_HELP = [
    "# pyqcow - مكتبة pyqcow للغة APL",
]

_PYQCOW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyqcow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYQCOW_CONSTS:
        return PYQCOW_CONSTS[word]
    if word in PYQCOW_FUNCS:
        return PYQCOW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYQCOW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYQCOW_TOKEN.sub(_pyqcow_replace, text)

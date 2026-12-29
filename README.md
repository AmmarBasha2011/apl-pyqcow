Last updated: 2026-12-18

# مكتبة pyqcow للغة APL

مكتبة pyqcow للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyqcow`.

## التثبيت

```
عمار مكتبة تحميل pyqcow
```

أو من داخل مشروعك:

```apl
استورد pyqcow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyqcow`، فلازم تكون متسطبة:

```
pip install libqcow-python
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باي_كيو_كو_افتح` | `pyqcow.open` | دالة |
| `باي_كيو_كو_افتح_ملف_وبجيكت` | `pyqcow.open_file_object` | دالة |
| `باي_كيو_كو_تشيك_ملف_سيجناتور` | `pyqcow.check_file_signature` | دالة |
| `باي_كيو_كو_تشيك_ملف_سيجناتور_ملف_وبجيكت` | `pyqcow.check_file_signature_file_object` | دالة |
| `باي_كيو_كو_جلب_فيرسيون` | `pyqcow.get_version` | دالة |
| `باي_كيو_كو_ملف` | `pyqcow.file` | دالة |
| `باي_كيو_كو_ملف_أغلق` | `pyqcow.file.close` | دالة |
| `باي_كيو_كو_ملف_ابحث` | `pyqcow.file.seek` | دالة |
| `باي_كيو_كو_ملف_ابحث_وفسيت` | `pyqcow.file.seek_offset` | دالة |
| `باي_كيو_كو_ملف_افتح` | `pyqcow.file.open` | دالة |
| `باي_كيو_كو_ملف_افتح_ملف_وبجيكت` | `pyqcow.file.open_file_object` | دالة |
| `باي_كيو_كو_ملف_اقرأ` | `pyqcow.file.read` | دالة |
| `باي_كيو_كو_ملف_اقرأ_بوفير` | `pyqcow.file.read_buffer` | دالة |
| `باي_كيو_كو_ملف_اقرأ_بوفير_عند_وفسيت` | `pyqcow.file.read_buffer_at_offset` | دالة |
| `باي_كيو_كو_ملف_تيل` | `pyqcow.file.tell` | دالة |
| `باي_كيو_كو_ملف_جلب_باكينج_فيلينام` | `pyqcow.file.get_backing_filename` | دالة |
| `باي_كيو_كو_ملف_جلب_ميديا_حجم` | `pyqcow.file.get_media_size` | دالة |
| `باي_كيو_كو_ملف_جلب_وفسيت` | `pyqcow.file.get_offset` | دالة |
| `باي_كيو_كو_ملف_سيجنال_ابورت` | `pyqcow.file.signal_abort` | دالة |
| `باي_كيو_كو_ملف_ضبط_بارينت` | `pyqcow.file.set_parent` | دالة |
| `باي_كيو_كو_ملف_ضبط_باسورد` | `pyqcow.file.set_password` | دالة |
| `باي_كيو_كو_ملف_هل_لوكيد` | `pyqcow.file.is_locked` | دالة |
| `باي_كيو_كو_ينكريبتيون_أنواع` | `pyqcow.encryption_types` | دالة |
| `باي_كيو_كو_ينكريبتيون_أنواع_AES_128_CBC` | `pyqcow.encryption_types.AES_128_CBC` | ثابت |
| `باي_كيو_كو_ينكريبتيون_أنواع_NONE` | `pyqcow.encryption_types.NONE` | ثابت |

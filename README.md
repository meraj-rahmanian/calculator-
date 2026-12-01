# ماشین‌حساب با Kivy

![Python](https://img.shields.io/badge/Python-3-blue?logo=python)
![Kivy](https://img.shields.io/badge/GUI-Kivy-blueviolet)
![Platform](https://img.shields.io/badge/Platform-Android%20%7C%20Windows%20%7C%20Linux-lightgrey)

اولین پروژه‌ی من — یه ماشین‌حساب ساده با Kivy که با گوشی و Pydroid نوشتم. قبلش فقط `print("1")` رو اجرا کرده بودم.

## امکانات

- چهار عمل اصلی: جمع، تفریق، ضرب (×) و تقسیم (÷)
- دکمه‌ی پاک‌کردن (c) و حذف رقم آخر (<-)
- دکمه‌ی `00` و ممیز (.)
- نمایش `Error` برای ورودی نامعتبر

## اجرا

```bash
pip install kivy
python calculator.py
```

## ساختار

- `calculator.py` — کل برنامه: رابط کاربری و منطق محاسبه در یک فایل

## نکته

محاسبه با `eval()` انجام می‌شود؛ برای یه ماشین‌حساب شخصی روی دستگاه خودت مشکلی نیست، ولی برای ورودی از منبع نامطمئن امن نیست.

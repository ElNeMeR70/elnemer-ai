"""
Sovereign Arabic NLP & Linguistic Utilities
"""
import re

class ArabicNLP:
    ARABIC_DIACRITICS = re.compile(r"[\u064B-\u0652\u0670\u0640]")

    @classmethod
    def strip_tashkeel(cls, text: str) -> str:
        """Remove vowels/diacritics and tatweel from Arabic text."""
        return cls.ARABIC_DIACRITICS.sub("", text)

    @classmethod
    def normalize_alif_ya(cls, text: str) -> str:
        """Normalize Alif (أ, إ, آ -> ا) and Ya/Alif Maqsura (ى -> ي)."""
        text = re.sub(r"[إأآٱ]", "ا", text)
        text = re.sub(r"ة", "ه", text)
        text = re.sub(r"ى", "ي", text)
        return text

    @classmethod
    def jummal_value(cls, text: str) -> int:
        """Calculate Hisab Al-Jummal (الأبجد الكبير) for Arabic text."""
        values = {
            'ا': 1, 'ب': 2, 'ج': 3, 'د': 4, 'ه': 5, 'و': 6, 'ز': 7, 'ح': 8, 'ط': 9,
            'ي': 10, 'ك': 20, 'ل': 30, 'م': 40, 'ن': 50, 'س': 60, 'ع': 70, 'ف': 80, 'ص': 90,
            'ق': 100, 'ر': 200, 'ش': 300, 'ت': 400, 'ث': 500, 'خ': 600, 'ذ': 700, 'ض': 800, 'ظ': 900, 'غ': 1000
        }
        cleaned = cls.strip_tashkeel(cls.normalize_alif_ya(text))
        return sum(values.get(ch, 0) for ch in cleaned)

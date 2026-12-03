#!/usr/bin/env python3
"""Generate static documentation translations with a local translation model.

This is a maintainer tool, not a site runtime dependency. It preserves Markdown,
code, formulas, URLs, identifiers, and product names; applies the clc-app glossary;
and records source hashes plus an automated back-translation review.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from dataclasses import dataclass
from itertools import zip_longest
from difflib import SequenceMatcher
from pathlib import Path
from typing import Callable

import ctranslate2
import sentencepiece as spm


_ZIP_SENTINEL = object()


def strict_zip(*iterables: object):
    """Zip iterables while retaining Python 3.10's strict length check."""

    for values in zip_longest(*iterables, fillvalue=_ZIP_SENTINEL):
        if any(value is _ZIP_SENTINEL for value in values):
            raise ValueError("zip() arguments have different lengths")
        yield values


def remove_suffix(value: str, suffix: str) -> str:
    """Return value without suffix, compatible with Python 3.8."""

    return value[: -len(suffix)] if suffix and value.endswith(suffix) else value


ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "docs/pages"
I18N = ROOT / "docs/i18n"
POLICY_REGISTRY = json.loads((I18N / "policy-locales.json").read_text())
ROUTING_ROLLOUT = json.loads((I18N / "routing-rollout.json").read_text())
ROUTING_ROUTES = set(ROUTING_ROLLOUT["source"]["affectedRoutes"])
POLICY_ROUTES = list(POLICY_REGISTRY["source"]["routes"])
POLICY_CATALOG_SOURCE = {
    "navigation": {
        "policies": "Policies",
        "privacy": "Privacy Notice",
        "dataProtection": "Data Protection",
        "childSafeguarding": "Child Safeguarding",
    },
    "notice": {
        "title": "Convenience translation.",
        "body": (
            "This translation is provided for convenience. "
            "The English text is the source text and controls unless applicable law requires otherwise."
        ),
        "englishSource": "Read the English source.",
    },
    "metadata": {
        "sourceVersion": "Source version",
        "englishPublicationDate": "English publication and effective date",
        "translationPublicationDate": "Translation publication date",
    },
}
LOCALES = ["ar", "zh", "zh-Hant", "dz", "de", "es", "fil", "fr", "hi", "it", "nl", "nl-BE", "pt", "sr", "uk", "sw"]
LANGUAGE_CODES = {
    "en": "eng_Latn",
    "ar": "arb_Arab",
    "de": "deu_Latn",
    "dz": "dzo_Tibt",
    "es": "spa_Latn",
    "fil": "tgl_Latn",
    "fr": "fra_Latn",
    "hi": "hin_Deva",
    "it": "ita_Latn",
    "nl": "nld_Latn",
    "nl-BE": "nld_Latn",
    "pt": "por_Latn",
    "sr": "srp_Cyrl",
    "sw": "swh_Latn",
    "uk": "ukr_Cyrl",
    "zh": "zho_Hans",
    "zh-Hant": "zho_Hant",
}
APP_BASELINE = "79b498f74e615f4a942122f91081f23beb8760ee"
TRANSLATION_DATES = {
    "ar": "10 October 2026",
    "de": "10 October 2026",
    "dz": "10 October 2026",
    "fr": "9 October 2026",
    "hi": "10 October 2026",
    "es": "9 October 2026",
    "fil": "10 October 2026",
    "it": "10 October 2026",
    "nl": "10 October 2026",
    "nl-BE": "11 October 2026",
    "pt": "10 October 2026",
    "sr": "10 October 2026",
    "sw": "10 October 2026",
    "uk": "10 October 2026",
    "zh": "10 October 2026",
    "zh-Hant": "10 October 2026",
}
UNCHANGED_NAMES = [
    "Cosmo-Local Credit",
    "CLC App",
    "Sarafu Network",
    "Grassroots Economics Foundation",
    "GEF",
    "Cloudflare Pages",
    "MapTiler",
    "ArcGIS World Geocoding",
    "Gnosis Chain",
    "Safe",
    "Data Protection Act, 2019",
    "Children Act, 2022",
    "Office of the Data Protection Commissioner",
    "ODPC",
    "Joseph Kimani",
    "William O. Ruddick",
    "Mohamed Sohail",
    "Protocol v1.1.0",
    "White Paper v0.8",
    "White Paper v0.9",
    "SwapPool",
    "SwapRouter",
    "Limiter",
    "Quoter",
    "VoucherFactory",
    "PoolFactory",
    "OpenZeppelin",
    "MiniSearch",
]
MANUAL_TRANSLATIONS = {
    "fil": {
        "cosmolocal.credit": "cosmolocal.credit",
        "Introduction": "Panimula",
        "Protocol": "Protokol",
        "Governance": "Pamamahala",
        "White Paper": "White Paper",
        "Getting started": "Magsimula",
        "Concepts and vocabulary": "Mga konsepto at bokabularyo",
        "Example": "Halimbawa",
        "History": "Kasaysayan",
        "Overview": "Pangkalahatang-ideya",
        "Smart contracts": "Mga smart contract",
        "Network architecture": "Arkitektura ng network",
        "Governance mechanics": "Mga mekanismo ng pamamahala",
        "Terms of Service": "Mga Tuntunin ng Serbisyo",
        "Executive summary": "Buod",
        "Commitment Pooling Protocol (CPP)": "Commitment Pooling Protocol (CPP)",
        "The accounting shift": "Pagbabago sa accounting",
        "Fulfillment, discharge & exchange": "Pagtupad, discharge at palitan",
        "Reusable forward-style collateral": "Muling nagagamit na forward-style collateral",
        "From isolated Pools to a federated network": "Mula sa hiwalay na mga Pool tungo sa isang pederadong network",
        "Proposed network liquidity & governance": "Iminungkahing liquidity at pamamahala ng network",
        "Proposed governance assets": "Iminungkahing mga asset ng pamamahala",
        "Technical scope & growth": "Teknikal na saklaw at paglago",
        "Proposed liquidity-program economics": "Iminungkahing ekonomiya ng programang liquidity",
        "Comprehensive risk framework": "Komprehensibong balangkas ng panganib",
        "Proposed liquidity-program term sheet": "Iminungkahing term sheet ng programang liquidity",
        "Glossary": "Talasalitaan",
        "Proposed KPI specification": "Iminungkahing espesipikasyon ng KPI",
        "Roadmap": "Roadmap",
        "Values & evaluation template": "Mga pagpapahalaga at template ng pagsusuri",
        "Legal & compliance note": "Tala sa batas at pagsunod",
        "Conclusion": "Konklusyon",
        "Math box": "Kahon ng matematika",
        "Fee waterfall": "Daloy ng mga bayarin",
        "KPI definitions": "Mga depinisyon ng KPI",
        "Launch parameters": "Mga parametro sa paglulunsad",
        "Worked example": "Halimbawang may pagkalkula",
        "Dataroom checklist": "Checklist ng dataroom",
        "Issuer": "tagapag-isyu",
        "Holder": "may hawak",
        "Steward": "Tagapangasiwa ng Pool",
        "Fulfillment": "pagtupad",
        "Discharge": "discharge",
        "Token": "token",
        "Voucher": "Voucher",
        "Wallet": "Wallet",
        "“Redeem”": "“Tubusin”",
        "“Retire voucher”": "“Retire voucher”",
        "“Credit limit”": "“Credit limit”",
        "“Credit limits”": "“Credit limits”",
        "Search": "Maghanap",
        "Close search dialog": "Isara ang paghahanap",
        "Toggle detail view": "Palitan ang detalye ng tingin",
        "Reset search": "I-reset ang paghahanap",
        "Navigate": "Mag-navigate",
        "Select": "Piliin",
        "Close": "Isara",
        "Reset": "I-reset",
        "Menu": "Menu",
        "On this page": "Sa pahinang ito",
        "Previous": "Nakaraan",
        "Next": "Susunod",
        "Copy": "Kopyahin",
        "Copied": "Nakopya",
        "Skip to content": "Lumaktaw sa nilalaman",
        "Ask in ChatGPT": "Magtanong sa ChatGPT",
        "Copy page for LLMs": "Kopyahin ang pahina para sa mga LLM",
        "Last updated:": "Huling na-update:",
        "Code group": "Pangkat ng code",
        "Terminal": "Terminal",
        "File": "File",
        "No results for": "Walang resulta para sa",
        "Top": "Itaas",
        "Scroll to top": "Bumalik sa itaas",
        "Page not found": "Hindi nakita ang pahina",
        "The page you were looking for could not be found.": "Hindi mahanap ang pahinang hinahanap mo.",
        "Go to home page": "Pumunta sa pangunahing pahina",
        "Scroll horizontally to view the full diagram.": "Mag-scroll pahalang upang makita ang buong diagram.",
        "The diagram could not be rendered": "Hindi maipakita ang diagram",
        "Convenience translation": "Salin para sa kaginhawaan",
        "Read the English Terms": "Basahin ang Mga Tuntunin sa Ingles",
        "About this translation": "Tungkol sa saling ito",
        "Read the English source": "Basahin ang Ingles na pinagmulan",
        "The superseded v0.7 PDF is available in English only.": "Ang pinalitang v0.7 PDF ay makukuha lamang sa Ingles.",
        "Version 0.7 PDF": "Bersyon 0.7 PDF",
        "SDK requirements.": "Mga kinakailangan ng SDK.",
    },
    "ar": {
        "cosmolocal.credit": "cosmolocal.credit",
        "Introduction": "مقدمة",
        "Protocol": "البروتوكول",
        "Governance": "الحوكمة",
        "White Paper": "الورقة البيضاء",
        "Getting started": "البدء",
        "Concepts and vocabulary": "المفاهيم والمصطلحات",
        "Example": "مثال",
        "History": "التاريخ",
        "Overview": "نظرة عامة",
        "Smart contracts": "العقود الذكية",
        "Network architecture": "بنية الشبكة",
        "Governance mechanics": "آليات الحوكمة",
        "Terms of Service": "شروط الخدمة",
        "Executive summary": "الملخص التنفيذي",
        "Commitment Pooling Protocol (CPP)": "بروتوكول تجميع الالتزامات (CPP)",
        "The accounting shift": "التحول في المحاسبة",
        "Fulfillment, discharge & exchange": "الوفاء والإبراء والتبادل",
        "Reusable forward-style collateral": "ضمان مستقبلي قابل لإعادة الاستخدام",
        "From isolated Pools to a federated network": "من صناديق منفصلة إلى شبكة اتحادية",
        "Proposed network liquidity & governance": "السيولة والحوكمة المقترحتان للشبكة",
        "Proposed governance assets": "أصول الحوكمة المقترحة",
        "Technical scope & growth": "النطاق التقني والنمو",
        "Proposed liquidity-program economics": "الاقتصاديات المقترحة لبرنامج السيولة",
        "Comprehensive risk framework": "إطار شامل للمخاطر",
        "Proposed liquidity-program term sheet": "ورقة الشروط المقترحة لبرنامج السيولة",
        "Glossary": "مسرد المصطلحات",
        "Proposed KPI specification": "المواصفات المقترحة لمؤشرات الأداء",
        "Roadmap": "خارطة الطريق",
        "Values & evaluation template": "القيم ونموذج التقييم",
        "Legal & compliance note": "ملاحظة قانونية ومتعلقة بالامتثال",
        "Conclusion": "الخلاصة",
        "Math box": "الإطار الرياضي",
        "Fee waterfall": "تسلسل توزيع الرسوم",
        "KPI definitions": "تعريفات مؤشرات الأداء",
        "Launch parameters": "معايير الإطلاق",
        "Worked example": "مثال تطبيقي",
        "Dataroom checklist": "قائمة التحقق لغرفة البيانات",
        "1. Commitment Pooling Protocol (CPP)": "1. بروتوكول تجميع الالتزامات (CPP)",
        "2. The accounting shift": "2. التحول في المحاسبة",
        "3. Fulfillment, discharge & exchange": "3. الوفاء والإبراء والتبادل",
        "4. Reusable forward-style collateral": "4. ضمان مستقبلي قابل لإعادة الاستخدام",
        "5. From isolated Pools to a federated network": "5. من صناديق منفصلة إلى شبكة اتحادية",
        "6. Proposed network liquidity & governance": "6. السيولة والحوكمة المقترحتان للشبكة",
        "7. Proposed governance assets": "7. أصول الحوكمة المقترحة",
        "8. Technical scope & growth": "8. النطاق التقني والنمو",
        "9. Proposed liquidity-program economics": "9. الاقتصاديات المقترحة لبرنامج السيولة",
        "10. Comprehensive risk framework": "10. إطار شامل للمخاطر",
        "11. Governance mechanics": "11. آليات الحوكمة",
        "12. Proposed liquidity-program term sheet": "12. ورقة الشروط المقترحة لبرنامج السيولة",
        "13. Glossary": "13. مسرد المصطلحات",
        "14. Proposed KPI specification": "14. المواصفات المقترحة لمؤشرات الأداء",
        "15. Roadmap": "15. خارطة الطريق",
        "16. Values & evaluation template": "16. القيم ونموذج التقييم",
        "17. Legal & compliance note": "17. ملاحظة قانونية ومتعلقة بالامتثال",
        "18. Conclusion": "18. الخلاصة",
        "Appendix A. Math box": "الملحق أ. الإطار الرياضي",
        "Appendix B. Fee waterfall": "الملحق ب. تسلسل توزيع الرسوم",
        "Appendix C. KPI definitions": "الملحق ج. تعريفات مؤشرات الأداء",
        "Appendix D. Launch parameters": "الملحق د. معايير الإطلاق",
        "Appendix E. Worked example": "الملحق هـ. مثال تطبيقي",
        "Appendix F. Dataroom checklist": "الملحق و. قائمة التحقق لغرفة البيانات",
        "Issuer": "الجهة المصدرة",
        "Holder": "الحامل",
        "Steward": "مشرف الصندوق",
        "Fulfillment": "الوفاء",
        "Discharge": "الإبراء",
        "Token": "الرمز الرقمي",
        "Voucher": "قسيمة",
        "Wallet": "المحفظة",
        "“Redeem”": "«استرداد»",
        "“Retire voucher”": "«سحب القسيمة من التداول»",
        "“Credit limit”": "«حد الائتمان»",
        "“Credit limits”": "«حدود الائتمان»",
        "Search": "بحث",
        "Close search dialog": "إغلاق نافذة البحث",
        "Toggle detail view": "تبديل عرض التفاصيل",
        "Reset search": "مسح البحث",
        "Navigate": "تنقّل",
        "Select": "اختيار",
        "Close": "إغلاق",
        "Reset": "إعادة ضبط",
        "Menu": "القائمة",
        "On this page": "في هذه الصفحة",
        "Previous": "السابق",
        "Next": "التالي",
        "Copy": "نسخ",
        "Copied": "تم النسخ",
        "Skip to content": "الانتقال إلى المحتوى",
        "Ask in ChatGPT": "اسأل في ChatGPT",
        "Copy page for LLMs": "نسخ الصفحة لنماذج اللغة",
        "Last updated:": "آخر تحديث:",
        "Code group": "مجموعة الشيفرة",
        "Terminal": "الطرفية",
        "File": "ملف",
        "No results for": "لا توجد نتائج لـ",
        "Top": "أعلى الصفحة",
        "Scroll to top": "التمرير إلى أعلى الصفحة",
        "Page not found": "الصفحة غير موجودة",
        "The page you were looking for could not be found.": "تعذر العثور على الصفحة التي تبحث عنها.",
        "Go to home page": "الذهاب إلى الصفحة الرئيسية",
        "Scroll horizontally to view the full diagram.": "مرّر أفقيًا لعرض المخطط كاملًا.",
        "The diagram could not be rendered": "تعذر عرض المخطط",
        "Convenience translation": "ترجمة للتيسير",
        "This translation is provided for convenience. The English Terms are the source text and control unless applicable law requires otherwise.": (
            "تُقدَّم هذه الترجمة للتيسير. النص الإنجليزي لشروط الخدمة هو النص "
            "المصدر والمرجع الحاكم، ما لم يقتضِ القانون المعمول به خلاف ذلك."
        ),
        "Read the English Terms": "اقرأ شروط الخدمة بالإنجليزية",
        "About this translation": "حول هذه الترجمة",
        "This is a translation of White Paper v0.8. The English source was published on 30 September 2026. This translation was published on 8 October 2026. English is the source text.": (
            "هذه مسودة أولى مترجمة من White Paper v0.8 للمراجعة. نُشر النص "
            "الإنجليزي المصدر في 30 سبتمبر 2026، وأُعدت هذه الترجمة في "
            "10 أكتوبر 2026. الإنجليزية هي لغة النص المصدر."
        ),
        "Read the English source": "اقرأ المصدر الإنجليزي",
        "The superseded v0.7 PDF is available in English only.": "يتوفر ملف PDF للإصدار السابق v0.7 بالإنجليزية فقط.",
        "Email: `info@grassecon.org`": "البريد الإلكتروني: `info@grassecon.org`",
        "Version 0.7 PDF": "ملف PDF للإصدار 0.7",
        "SDK requirements.": "متطلبات SDK.",
    },
    "sr": {
        "cosmolocal.credit": "cosmolocal.credit",
        "Introduction": "Увод",
        "Protocol": "Протокол",
        "Governance": "Управљање",
        "White Paper": "Бела књига",
        "Getting started": "Почетак рада",
        "Concepts and vocabulary": "Појмови и речник",
        "Example": "Пример",
        "History": "Историја",
        "Overview": "Преглед",
        "Smart contracts": "Паметни уговори",
        "Network architecture": "Архитектура мреже",
        "Governance mechanics": "Механизми управљања",
        "Terms of Service": "Услови коришћења",
        "Executive summary": "Сажетак",
        "Commitment Pooling Protocol (CPP)": "Протокол удруживања обавеза (CPP)",
        "The accounting shift": "Промена рачуноводственог приступа",
        "Fulfillment, discharge & exchange": "Испуњење, раздужење и размена",
        "Reusable forward-style collateral": "Поново употребљиво обезбеђење налик форварду",
        "From isolated Pools to a federated network": "Од изолованих Тржница до повезане мреже",
        "Proposed network liquidity & governance": "Предложена ликвидност мреже и управљање",
        "Proposed governance assets": "Предложена средства управљања",
        "Technical scope & growth": "Технички обим и развој",
        "Proposed liquidity-program economics": "Предложена економика програма ликвидности",
        "Comprehensive risk framework": "Свеобухватни оквир за ризике",
        "Proposed liquidity-program term sheet": "Предложени услови програма ликвидности",
        "Glossary": "Речник",
        "Proposed KPI specification": "Предложена спецификација KPI показатеља",
        "Roadmap": "План развоја",
        "Values & evaluation template": "Вредности и образац за процену",
        "Legal & compliance note": "Правна напомена и усклађеност",
        "Conclusion": "Закључак",
        "Math box": "Математички оквир",
        "Fee waterfall": "Редослед расподеле накнада",
        "KPI definitions": "Дефиниције KPI показатеља",
        "Launch parameters": "Параметри покретања",
        "Worked example": "Разрађени пример",
        "Dataroom checklist": "Контролна листа документације",
        "1. Commitment Pooling Protocol (CPP)": "1. Протокол удруживања обавеза (CPP)",
        "2. The accounting shift": "2. Промена рачуноводственог приступа",
        "3. Fulfillment, discharge & exchange": "3. Испуњење, раздужење и размена",
        "4. Reusable forward-style collateral": "4. Поново употребљиво обезбеђење налик форварду",
        "5. From isolated Pools to a federated network": "5. Од изолованих Тржница до повезане мреже",
        "6. Proposed network liquidity & governance": "6. Предложена ликвидност мреже и управљање",
        "7. Proposed governance assets": "7. Предложена средства управљања",
        "8. Technical scope & growth": "8. Технички обим и развој",
        "9. Proposed liquidity-program economics": "9. Предложена економика програма ликвидности",
        "10. Comprehensive risk framework": "10. Свеобухватни оквир за ризике",
        "11. Governance mechanics": "11. Механизми управљања",
        "12. Proposed liquidity-program term sheet": "12. Предложени услови програма ликвидности",
        "13. Glossary": "13. Речник",
        "14. Proposed KPI specification": "14. Предложена спецификација KPI показатеља",
        "15. Roadmap": "15. План развоја",
        "16. Values & evaluation template": "16. Вредности и образац за процену",
        "17. Legal & compliance note": "17. Правна напомена и усклађеност",
        "18. Conclusion": "18. Закључак",
        "Appendix A. Math box": "Додатак A. Математички оквир",
        "Appendix B. Fee waterfall": "Додатак B. Редослед расподеле накнада",
        "Appendix C. KPI definitions": "Додатак C. Дефиниције KPI показатеља",
        "Appendix D. Launch parameters": "Додатак D. Параметри покретања",
        "Appendix E. Worked example": "Додатак E. Разрађени пример",
        "Appendix F. Dataroom checklist": "Додатак F. Контролна листа документације",
        "Issuer": "Издавалац",
        "Holder": "Ималац",
        "Steward": "Управник Тржнице",
        "Fulfillment": "Испуњење",
        "Discharge": "Раздужење",
        "Token": "Токен",
        "Voucher": "Ваучер",
        "Wallet": "Новчаник",
        "“Redeem”": "„Искористи“",
        "“Retire voucher”": "„Повуци ваучер“",
        "“Credit limit”": "„Кредитни лимит“",
        "“Credit limits”": "„Кредитни лимити“",
        "You": "Ви",
        "you": "ви",
        "User": "Корисник",
        "Search": "Претрага",
        "Close search dialog": "Затвори прозор претраге",
        "Toggle detail view": "Промени приказ детаља",
        "Reset search": "Обриши претрагу",
        "Navigate": "Кретање",
        "Select": "Изабери",
        "Close": "Затвори",
        "Reset": "Обриши",
        "Menu": "Мени",
        "On this page": "На овој страници",
        "Previous": "Претходно",
        "Next": "Следеће",
        "Copy": "Копирај",
        "Copied": "Копирано",
        "Skip to content": "Пређи на садржај",
        "Ask in ChatGPT": "Питај ChatGPT",
        "Copy page for LLMs": "Копирај страницу за LLM",
        "Last updated:": "Последње ажурирање:",
        "Code group": "Група кода",
        "Terminal": "Терминал",
        "File": "Датотека",
        "No results for": "Нема резултата за",
        "Top": "Врх",
        "Scroll to top": "Врати се на врх",
        "Page not found": "Страница није пронађена",
        "The page you were looking for could not be found.": "Страница коју тражите није пронађена.",
        "Go to home page": "Иди на почетну страницу",
        "Scroll horizontally to view the full diagram.": "Померите приказ водоравно да бисте видели цео дијаграм.",
        "The diagram could not be rendered": "Дијаграм није могао да се прикаже",
        "Convenience translation": "Превод ради лакшег читања",
        "This translation is provided for convenience. The English Terms are the source text and control unless applicable law requires otherwise.": (
            "Овај превод је дат ради лакшег читања. Енглески Услови су "
            "изворни и меродавни текст, осим ако важећи закон не захтева другачије."
        ),
        "Read the English Terms": "Прочитајте Услове на енглеском",
        "About this translation": "О овом преводу",
        "This is a translation of White Paper v0.8. The English source was published on 30 September 2026. This translation was published on 8 October 2026. English is the source text.": (
            "Ово је први превод White Paper v0.8 за преглед. Енглески изворни "
            "текст објављен је 30. септембра 2026. Овај превод је припремљен "
            "10. октобра 2026. Енглеска верзија је изворни текст."
        ),
        "Read the English source": "Прочитајте енглески извор",
        "The superseded v0.7 PDF is available in English only.": "Замењени PDF верзије v0.7 доступан је само на енглеском.",
        "Email: `info@grassecon.org`": "Е-пошта: `info@grassecon.org`",
        "Version 0.7 PDF": "PDF верзије 0.7",
        "SDK requirements.": "Захтеви за SDK.",
    },
    "uk": {
        "cosmolocal.credit": "cosmolocal.credit",
        "Introduction": "Вступ",
        "Protocol": "Протокол",
        "Governance": "Управління",
        "White Paper": "Біла книга",
        "Getting started": "Початок роботи",
        "Concepts and vocabulary": "Поняття й термінологія",
        "Example": "Приклад",
        "History": "Історія",
        "Overview": "Огляд",
        "Smart contracts": "Смартконтракти",
        "Network architecture": "Архітектура мережі",
        "Governance mechanics": "Механізми управління",
        "Terms of Service": "Умови користування",
        "Executive summary": "Короткий виклад",
        "Commitment Pooling Protocol (CPP)": "Протокол об’єднання зобов’язань (CPP)",
        "The accounting shift": "Зміна підходу до обліку",
        "Fulfillment, discharge & exchange": "Виконання, списання й обмін",
        "Reusable forward-style collateral": "Багаторазове забезпечення форвардного типу",
        "From isolated Pools to a federated network": "Від ізольованих Пулів до федеративної мережі",
        "Proposed network liquidity & governance": "Пропонована ліквідність мережі й управління",
        "Proposed governance assets": "Пропоновані активи управління",
        "Technical scope & growth": "Технічний обсяг і розвиток",
        "Proposed liquidity-program economics": "Пропонована економіка програми ліквідності",
        "Comprehensive risk framework": "Комплексна система ризиків",
        "Proposed liquidity-program term sheet": "Пропоновані умови програми ліквідності",
        "Glossary": "Глосарій",
        "Proposed KPI specification": "Пропонована специфікація KPI",
        "Roadmap": "Дорожня карта",
        "Values & evaluation template": "Шаблон цінностей і оцінювання",
        "Legal & compliance note": "Правове застереження й відповідність вимогам",
        "Conclusion": "Висновок",
        "Math box": "Математичний блок",
        "Fee waterfall": "Черговість розподілу комісій",
        "KPI definitions": "Визначення KPI",
        "Launch parameters": "Параметри запуску",
        "Worked example": "Розгорнутий приклад",
        "Dataroom checklist": "Контрольний список кімнати даних",
        "1. Commitment Pooling Protocol (CPP)": "1. Протокол об’єднання зобов’язань (CPP)",
        "2. The accounting shift": "2. Зміна підходу до обліку",
        "3. Fulfillment, discharge & exchange": "3. Виконання, списання й обмін",
        "4. Reusable forward-style collateral": "4. Багаторазове забезпечення форвардного типу",
        "5. From isolated Pools to a federated network": "5. Від ізольованих Пулів до федеративної мережі",
        "6. Proposed network liquidity & governance": "6. Пропонована ліквідність мережі й управління",
        "7. Proposed governance assets": "7. Пропоновані активи управління",
        "8. Technical scope & growth": "8. Технічний обсяг і розвиток",
        "9. Proposed liquidity-program economics": "9. Пропонована економіка програми ліквідності",
        "10. Comprehensive risk framework": "10. Комплексна система ризиків",
        "11. Governance mechanics": "11. Механізми управління",
        "12. Proposed liquidity-program term sheet": "12. Пропоновані умови програми ліквідності",
        "13. Glossary": "13. Глосарій",
        "14. Proposed KPI specification": "14. Пропонована специфікація KPI",
        "15. Roadmap": "15. Дорожня карта",
        "16. Values & evaluation template": "16. Шаблон цінностей і оцінювання",
        "17. Legal & compliance note": "17. Правове застереження й відповідність вимогам",
        "18. Conclusion": "18. Висновок",
        "Appendix A. Math box": "Додаток A. Математичний блок",
        "Appendix B. Fee waterfall": "Додаток B. Черговість розподілу комісій",
        "Appendix C. KPI definitions": "Додаток C. Визначення KPI",
        "Appendix D. Launch parameters": "Додаток D. Параметри запуску",
        "Appendix E. Worked example": "Додаток E. Розгорнутий приклад",
        "Appendix F. Dataroom checklist": "Додаток F. Контрольний список кімнати даних",
        "Issuer": "Емітент",
        "Holder": "Власник",
        "Steward": "Куратор Пулу",
        "Fulfillment": "Виконання",
        "Discharge": "Списання",
        "Token": "Токен",
        "Voucher": "Ваучер",
        "Wallet": "Гаманець",
        "“Redeem”": "«Погасити»",
        "“Retire voucher”": "«Вивести ваучер з обігу»",
        "“Credit limit”": "«Кредитний ліміт»",
        "“Credit limits”": "«Кредитні ліміти»",
        "You": "Ви",
        "you": "ви",
        "User": "Користувач",
        "Search": "Пошук",
        "Close search dialog": "Закрити вікно пошуку",
        "Toggle detail view": "Перемкнути докладний перегляд",
        "Reset search": "Скинути пошук",
        "Navigate": "Перейти",
        "Select": "Вибрати",
        "Close": "Закрити",
        "Reset": "Скинути",
        "Menu": "Меню",
        "On this page": "На цій сторінці",
        "Previous": "Назад",
        "Next": "Далі",
        "Copy": "Копіювати",
        "Copied": "Скопійовано",
        "Skip to content": "Перейти до вмісту",
        "Ask in ChatGPT": "Запитати в ChatGPT",
        "Copy page for LLMs": "Копіювати сторінку для LLM",
        "Last updated:": "Останнє оновлення:",
        "Code group": "Група коду",
        "Terminal": "Термінал",
        "File": "Файл",
        "No results for": "Немає результатів для",
        "Top": "На початок",
        "Scroll to top": "Прокрутити на початок",
        "Page not found": "Сторінку не знайдено",
        "The page you were looking for could not be found.": "Не вдалося знайти сторінку, яку ви шукали.",
        "Go to home page": "На головну сторінку",
        "Scroll horizontally to view the full diagram.": "Прокрутіть горизонтально, щоб переглянути всю діаграму.",
        "The diagram could not be rendered": "Не вдалося відобразити діаграму",
        "Convenience translation": "Перший переклад для перевірки",
        "This translation is provided for convenience. The English Terms are the source text and control unless applicable law requires otherwise.": (
            "Цей переклад надано для зручності. Англійські Умови є вихідним і "
            "визначальним текстом, якщо застосовне право не вимагає іншого."
        ),
        "Read the English Terms": "Прочитати Умови англійською",
        "About this translation": "Про цей переклад",
        "This is a translation of White Paper v0.8. The English source was published on 30 September 2026. This translation was published on 8 October 2026. English is the source text.": (
            "Це перший переклад White Paper v0.8 для перевірки. Англійський "
            "вихідний текст опубліковано 30 вересня 2026 року. Цей переклад "
            "підготовлено 10 жовтня 2026 року. Англійська версія є вихідним текстом."
        ),
        "Read the English source": "Прочитати англійський вихідний текст",
        "The superseded v0.7 PDF is available in English only.": "Замінена версія PDF v0.7 доступна лише англійською.",
        "Email: `info@grassecon.org`": "Електронна пошта: `info@grassecon.org`",
        "Version 0.7 PDF": "PDF версії 0.7",
        "SDK requirements.": "Вимоги до SDK.",
    },
    "de": {
        "cosmolocal.credit": "cosmolocal.credit",
        "Introduction": "Einführung",
        "Protocol": "Protokoll",
        "Governance": "Governance",
        "White Paper": "Whitepaper",
        "Getting started": "Erste Schritte",
        "Concepts and vocabulary": "Konzepte und Begriffe",
        "Example": "Beispiel",
        "History": "Geschichte",
        "Overview": "Überblick",
        "Smart contracts": "Smart Contracts",
        "Network architecture": "Netzwerkarchitektur",
        "Governance mechanics": "Governance-Mechanismen",
        "Terms of Service": "Nutzungsbedingungen",
        "Executive summary": "Zusammenfassung",
        "Commitment Pooling Protocol (CPP)": "Commitment Pooling Protocol (CPP)",
        "The accounting shift": "Der Wandel in der Bilanzierung",
        "Fulfillment, discharge & exchange": "Erfüllung, Ausbuchung und Tausch",
        "Reusable forward-style collateral": "Wiederverwendbare terminähnliche Sicherheiten",
        "From isolated Pools to a federated network": "Von isolierten Fonds zu einem föderierten Netzwerk",
        "Proposed network liquidity & governance": "Vorgeschlagene Netzwerkliquidität und Governance",
        "Proposed governance assets": "Vorgeschlagene Governance-Vermögenswerte",
        "Technical scope & growth": "Technischer Umfang und Wachstum",
        "Proposed liquidity-program economics": "Vorgeschlagene Ökonomie des Liquiditätsprogramms",
        "Comprehensive risk framework": "Umfassender Risikorahmen",
        "Proposed liquidity-program term sheet": "Vorgeschlagene Konditionen des Liquiditätsprogramms",
        "Glossary": "Glossar",
        "Proposed KPI specification": "Vorgeschlagene KPI-Spezifikation",
        "Roadmap": "Fahrplan",
        "Values & evaluation template": "Werte- und Bewertungsvorlage",
        "Legal & compliance note": "Rechtlicher und regulatorischer Hinweis",
        "Conclusion": "Fazit",
        "Math box": "Mathematischer Kasten",
        "Fee waterfall": "Gebührenverteilung",
        "KPI definitions": "KPI-Definitionen",
        "Launch parameters": "Startparameter",
        "Worked example": "Ausführliches Beispiel",
        "Dataroom checklist": "Datenraum-Checkliste",
        "1. Commitment Pooling Protocol (CPP)": "1. Commitment Pooling Protocol (CPP)",
        "2. The accounting shift": "2. Der Wandel in der Bilanzierung",
        "3. Fulfillment, discharge & exchange": "3. Erfüllung, Ausbuchung und Tausch",
        "4. Reusable forward-style collateral": "4. Wiederverwendbare terminähnliche Sicherheiten",
        "5. From isolated Pools to a federated network": "5. Von isolierten Fonds zu einem föderierten Netzwerk",
        "6. Proposed network liquidity & governance": "6. Vorgeschlagene Netzwerkliquidität und Governance",
        "7. Proposed governance assets": "7. Vorgeschlagene Governance-Vermögenswerte",
        "8. Technical scope & growth": "8. Technischer Umfang und Wachstum",
        "9. Proposed liquidity-program economics": "9. Vorgeschlagene Ökonomie des Liquiditätsprogramms",
        "10. Comprehensive risk framework": "10. Umfassender Risikorahmen",
        "11. Governance mechanics": "11. Governance-Mechanismen",
        "12. Proposed liquidity-program term sheet": "12. Vorgeschlagene Konditionen des Liquiditätsprogramms",
        "13. Glossary": "13. Glossar",
        "14. Proposed KPI specification": "14. Vorgeschlagene KPI-Spezifikation",
        "15. Roadmap": "15. Fahrplan",
        "16. Values & evaluation template": "16. Werte- und Bewertungsvorlage",
        "17. Legal & compliance note": "17. Rechtlicher und regulatorischer Hinweis",
        "18. Conclusion": "18. Fazit",
        "Appendix A. Math box": "Anhang A. Mathematischer Kasten",
        "Appendix B. Fee waterfall": "Anhang B. Gebührenverteilung",
        "Appendix C. KPI definitions": "Anhang C. KPI-Definitionen",
        "Appendix D. Launch parameters": "Anhang D. Startparameter",
        "Appendix E. Worked example": "Anhang E. Ausführliches Beispiel",
        "Appendix F. Dataroom checklist": "Anhang F. Datenraum-Checkliste",
        "Issuer": "Herausgeber",
        "Holder": "Inhaber",
        "Steward": "Fonds-Verantwortliche Person",
        "Fulfillment": "Erfüllung",
        "Discharge": "Ausbuchung",
        "Token": "Token",
        "Voucher": "Gutschein",
        "Wallet": "Geldbörse",
        "“Redeem”": "„Einlösen“",
        "“Retire voucher”": "„Gutschein stilllegen“",
        "“Credit limit”": "„Kreditlimit“",
        "“Credit limits”": "„Kreditlimits“",
        "You": "Sie",
        "you": "Sie",
        "User": "Nutzer",
        "Search": "Suchen",
        "Close search dialog": "Suchdialog schließen",
        "Toggle detail view": "Detailansicht umschalten",
        "Reset search": "Suche zurücksetzen",
        "Navigate": "Navigieren",
        "Select": "Auswählen",
        "Close": "Schließen",
        "Reset": "Zurücksetzen",
        "Menu": "Menü",
        "On this page": "Auf dieser Seite",
        "Previous": "Zurück",
        "Next": "Weiter",
        "Copy": "Kopieren",
        "Copied": "Kopiert",
        "Skip to content": "Zum Inhalt springen",
        "Ask in ChatGPT": "In ChatGPT fragen",
        "Copy page for LLMs": "Seite für LLMs kopieren",
        "Last updated:": "Zuletzt aktualisiert:",
        "Code group": "Codegruppe",
        "Terminal": "Terminal",
        "File": "Datei",
        "No results for": "Keine Ergebnisse für",
        "Top": "Anfang",
        "Scroll to top": "Nach oben scrollen",
        "Page not found": "Seite nicht gefunden",
        "The page you were looking for could not be found.": "Die gesuchte Seite wurde nicht gefunden.",
        "Go to home page": "Zur Startseite",
        "Scroll horizontally to view the full diagram.": "Horizontal scrollen, um das vollständige Diagramm anzuzeigen.",
        "The diagram could not be rendered": "Das Diagramm konnte nicht dargestellt werden",
        "Convenience translation": "Erste Übersetzung zur Überprüfung",
        "This translation is provided for convenience. The English Terms are the source text and control unless applicable law requires otherwise.": (
            "Diese Übersetzung dient der leichteren Lesbarkeit. Die englischen Nutzungsbedingungen "
            "sind der Ausgangstext und maßgeblich, soweit das anwendbare Recht nichts anderes verlangt."
        ),
        "Read the English Terms": "Englische Nutzungsbedingungen lesen",
        "About this translation": "Über diese Übersetzung",
        "This is a translation of White Paper v0.8. The English source was published on 30 September 2026. This translation was published on 8 October 2026. English is the source text.": (
            "Dies ist eine erste Übersetzung des Whitepaper v0.8 zur Überprüfung. Der englische "
            "Ausgangstext wurde am 30. September 2026 veröffentlicht. Diese Übersetzung wurde "
            "am 10. Oktober 2026 erstellt. Englisch ist der Ausgangstext."
        ),
        "Read the English source": "Englischen Ausgangstext lesen",
        "The superseded v0.7 PDF is available in English only.": "Das überholte PDF der Version 0.7 ist nur auf Englisch verfügbar.",
        "Email: `info@grassecon.org`": "E-Mail: `info@grassecon.org`",
        "Version 0.7 PDF": "PDF der Version 0.7",
        "SDK requirements.": "SDK-Anforderungen.",
    },
    "sw": {
        "cosmolocal.credit": "cosmolocal.credit",
        "Introduction": "Utangulizi",
        "Protocol": "Itifaki",
        "Governance": "Utawala",
        "White Paper": "Waraka Mweupe",
        "Getting started": "Kuanza",
        "Concepts and vocabulary": "Dhana na msamiati",
        "Example": "Mfano",
        "History": "Historia",
        "Overview": "Muhtasari",
        "Smart contracts": "Mikataba mahiri",
        "Network architecture": "Muundo wa mtandao",
        "Governance mechanics": "Taratibu za utawala",
        "Terms of Service": "Masharti ya Huduma",
        "Executive summary": "Muhtasari mkuu",
        "Commitment Pooling Protocol (CPP)": "Itifaki ya Kuunganisha Ahadi (CPP)",
        "The accounting shift": "Mabadiliko ya uhasibu",
        "Fulfillment, discharge & exchange": "Utekelezaji, ukomo na ubadilishaji",
        "Reusable forward-style collateral": "Dhamana inayoweza kutumiwa tena",
        "From isolated Pools to a federated network": "Kutoka Vikundi vilivyojitenga hadi mtandao uliounganishwa",
        "Proposed network liquidity & governance": "Ukwasi na utawala wa mtandao unaopendekezwa",
        "Proposed governance assets": "Rasilimali za utawala zinazopendekezwa",
        "Technical scope & growth": "Upeo wa kiufundi na ukuaji",
        "Proposed liquidity-program economics": "Uchumi wa mpango wa ukwasi unaopendekezwa",
        "Comprehensive risk framework": "Mfumo mpana wa hatari",
        "Proposed liquidity-program term sheet": "Muhtasari wa masharti ya mpango wa ukwasi unaopendekezwa",
        "Glossary": "Faharasa",
        "Proposed KPI specification": "Maelezo yanayopendekezwa ya KPI",
        "Roadmap": "Mpango wa utekelezaji",
        "Values & evaluation template": "Kiolezo cha maadili na tathmini",
        "Legal & compliance note": "Dokezo la kisheria na uzingatiaji",
        "Conclusion": "Hitimisho",
        "Math box": "Sanduku la hesabu",
        "Fee waterfall": "Mgawanyo wa ada",
        "KPI definitions": "Ufafanuzi wa KPI",
        "Launch parameters": "Vigezo vya uzinduzi",
        "Worked example": "Mfano uliofafanuliwa",
        "Dataroom checklist": "Orodha ya ukaguzi wa chumba cha data",
        "1. Commitment Pooling Protocol (CPP)": "1. Itifaki ya Kuunganisha Ahadi (CPP)",
        "2. The accounting shift": "2. Mabadiliko ya uhasibu",
        "3. Fulfillment, discharge & exchange": "3. Utekelezaji, ukomo na ubadilishaji",
        "4. Reusable forward-style collateral": "4. Dhamana inayoweza kutumiwa tena",
        "5. From isolated Pools to a federated network": "5. Kutoka Vikundi vilivyojitenga hadi mtandao uliounganishwa",
        "6. Proposed network liquidity & governance": "6. Ukwasi na utawala wa mtandao unaopendekezwa",
        "7. Proposed governance assets": "7. Rasilimali za utawala zinazopendekezwa",
        "8. Technical scope & growth": "8. Upeo wa kiufundi na ukuaji",
        "9. Proposed liquidity-program economics": "9. Uchumi wa mpango wa ukwasi unaopendekezwa",
        "10. Comprehensive risk framework": "10. Mfumo mpana wa hatari",
        "11. Governance mechanics": "11. Taratibu za utawala",
        "12. Proposed liquidity-program term sheet": "12. Muhtasari wa masharti ya mpango wa ukwasi unaopendekezwa",
        "13. Glossary": "13. Faharasa",
        "14. Proposed KPI specification": "14. Maelezo yanayopendekezwa ya KPI",
        "15. Roadmap": "15. Mpango wa utekelezaji",
        "16. Values & evaluation template": "16. Kiolezo cha maadili na tathmini",
        "17. Legal & compliance note": "17. Dokezo la kisheria na uzingatiaji",
        "18. Conclusion": "18. Hitimisho",
        "Appendix A. Math box": "Kiambatisho A. Sanduku la hesabu",
        "Appendix B. Fee waterfall": "Kiambatisho B. Mgawanyo wa ada",
        "Appendix C. KPI definitions": "Kiambatisho C. Ufafanuzi wa KPI",
        "Appendix D. Launch parameters": "Kiambatisho D. Vigezo vya uzinduzi",
        "Appendix E. Worked example": "Kiambatisho E. Mfano uliofafanuliwa",
        "Appendix F. Dataroom checklist": "Kiambatisho F. Orodha ya ukaguzi wa chumba cha data",
        "Issuer": "Mtoaji",
        "Holder": "Mmiliki",
        "Steward": "Msimamizi wa Kikundi",
        "Fulfillment": "Utekelezaji",
        "Discharge": "Ukomo",
        "Token": "Tokeni",
        "Voucher": "Vocha",
        "Wallet": "Mkoba",
        "“Redeem”": "“Komboa”",
        "“Retire voucher”": "“Staafisha vocha”",
        "“Credit limit”": "“Kikomo cha mkopo”",
        "“Credit limits”": "“Vikomo vya mkopo”",
        "You": "Wewe",
        "you": "wewe",
        "User": "Mtumiaji",
        "Search": "Tafuta",
        "Close search dialog": "Funga dirisha la utafutaji",
        "Toggle detail view": "Badilisha mwonekano wa maelezo",
        "Reset search": "Anzisha utafutaji upya",
        "Navigate": "Sogeza",
        "Select": "Chagua",
        "Close": "Funga",
        "Reset": "Anzisha upya",
        "Menu": "Menyu",
        "On this page": "Katika ukurasa huu",
        "Previous": "Iliyotangulia",
        "Next": "Inayofuata",
        "Copy": "Nakili",
        "Copied": "Imenakiliwa",
        "Skip to content": "Nenda kwenye maudhui",
        "Ask in ChatGPT": "Uliza katika ChatGPT",
        "Copy page for LLMs": "Nakili ukurasa kwa ajili ya LLM",
        "Last updated:": "Ilisasishwa mwisho:",
        "Code group": "Kikundi cha msimbo",
        "Terminal": "Terminali",
        "File": "Faili",
        "No results for": "Hakuna matokeo ya",
        "Top": "Juu",
        "Scroll to top": "Rudi juu",
        "Page not found": "Ukurasa haujapatikana",
        "The page you were looking for could not be found.": "Ukurasa uliokuwa unatafuta haujapatikana.",
        "Go to home page": "Nenda kwenye ukurasa wa mwanzo",
        "Scroll horizontally to view the full diagram.": "Sogeza upande kwa upande ili kuona mchoro mzima.",
        "The diagram could not be rendered": "Mchoro haukuweza kuonyeshwa",
        "Convenience translation": "Tafsiri ya kwanza kwa ajili ya ukaguzi",
        "This translation is provided for convenience. The English Terms are the source text and control unless applicable law requires otherwise.": (
            "Tafsiri hii imetolewa ili kurahisisha usomaji. Masharti ya Kiingereza ndiyo "
            "maandishi asili na yanatawala, isipokuwa sheria inayotumika ihitaji vinginevyo."
        ),
        "Read the English Terms": "Soma Masharti ya Kiingereza",
        "About this translation": "Kuhusu tafsiri hii",
        "This is a translation of White Paper v0.8. The English source was published on 30 September 2026. This translation was published on 8 October 2026. English is the source text.": (
            "Hii ni tafsiri ya kwanza ya Waraka Mweupe v0.8, iliyoandaliwa kwa ajili ya ukaguzi. "
            "Maandishi asili ya Kiingereza yalichapishwa tarehe 30 Septemba 2026. Tafsiri hii "
            "iliandaliwa tarehe 10 Oktoba 2026. Kiingereza ndicho chanzo cha maandishi."
        ),
        "Read the English source": "Soma chanzo cha Kiingereza",
        "The superseded v0.7 PDF is available in English only.": "PDF ya v0.7 iliyopitwa na wakati inapatikana kwa Kiingereza pekee.",
        "Email: `info@grassecon.org`": "Barua pepe: `info@grassecon.org`",
        "Version 0.7 PDF": "PDF ya toleo la 0.7",
        "SDK requirements.": "Mahitaji ya SDK.",
    },
    "it": {
        "cosmolocal.credit": "cosmolocal.credit",
        "Introduction": "Introduzione",
        "Protocol": "Protocollo",
        "Governance": "Governance",
        "White Paper": "Libro bianco",
        "Getting started": "Per iniziare",
        "Concepts and vocabulary": "Concetti e vocabolario",
        "Example": "Esempio",
        "History": "Storia",
        "Overview": "Panoramica",
        "Smart contracts": "Contratti intelligenti",
        "Network architecture": "Architettura della rete",
        "Governance mechanics": "Meccanismi di governance",
        "Terms of Service": "Termini di servizio",
        "Executive summary": "Sintesi",
        "Commitment Pooling Protocol (CPP)": "Protocollo di messa in comune degli impegni (CPP)",
        "The accounting shift": "Il cambiamento contabile",
        "Fulfillment, discharge & exchange": "Adempimento, estinzione e scambio",
        "Reusable forward-style collateral": "Garanzia riutilizzabile di tipo forward",
        "From isolated Pools to a federated network": "Da Fondi isolati a una rete federata",
        "Proposed network liquidity & governance": "Liquidità e governance di rete proposte",
        "Proposed governance assets": "Asset di governance proposti",
        "Technical scope & growth": "Ambito tecnico e crescita",
        "Proposed liquidity-program economics": "Economia proposta del programma di liquidità",
        "Comprehensive risk framework": "Quadro completo dei rischi",
        "Proposed liquidity-program term sheet": "Term sheet proposto del programma di liquidità",
        "Glossary": "Glossario",
        "Proposed KPI specification": "Specifica KPI proposta",
        "Roadmap": "Tabella di marcia",
        "Values & evaluation template": "Modello di valori e valutazione",
        "Legal & compliance note": "Nota legale e di conformità",
        "Conclusion": "Conclusione",
        "Math box": "Riquadro matematico",
        "Fee waterfall": "Distribuzione delle commissioni",
        "KPI definitions": "Definizioni dei KPI",
        "Launch parameters": "Parametri di lancio",
        "Worked example": "Esempio pratico",
        "Dataroom checklist": "Lista di controllo della data room",
        "1. Commitment Pooling Protocol (CPP)": "1. Protocollo di messa in comune degli impegni (CPP)",
        "2. The accounting shift": "2. Il cambiamento contabile",
        "3. Fulfillment, discharge & exchange": "3. Adempimento, estinzione e scambio",
        "4. Reusable forward-style collateral": "4. Garanzia riutilizzabile di tipo forward",
        "5. From isolated Pools to a federated network": "5. Da Fondi isolati a una rete federata",
        "6. Proposed network liquidity & governance": "6. Liquidità e governance di rete proposte",
        "7. Proposed governance assets": "7. Asset di governance proposti",
        "8. Technical scope & growth": "8. Ambito tecnico e crescita",
        "9. Proposed liquidity-program economics": "9. Economia proposta del programma di liquidità",
        "10. Comprehensive risk framework": "10. Quadro completo dei rischi",
        "11. Governance mechanics": "11. Meccanismi di governance",
        "12. Proposed liquidity-program term sheet": "12. Term sheet proposto del programma di liquidità",
        "13. Glossary": "13. Glossario",
        "14. Proposed KPI specification": "14. Specifica KPI proposta",
        "15. Roadmap": "15. Tabella di marcia",
        "16. Values & evaluation template": "16. Modello di valori e valutazione",
        "17. Legal & compliance note": "17. Nota legale e di conformità",
        "18. Conclusion": "18. Conclusione",
        "Appendix A. Math box": "Appendice A. Riquadro matematico",
        "Appendix B. Fee waterfall": "Appendice B. Distribuzione delle commissioni",
        "Appendix C. KPI definitions": "Appendice C. Definizioni dei KPI",
        "Appendix D. Launch parameters": "Appendice D. Parametri di lancio",
        "Appendix E. Worked example": "Appendice E. Esempio pratico",
        "Appendix F. Dataroom checklist": "Appendice F. Lista di controllo della data room",
        "Issuer": "Emittente",
        "Holder": "Titolare",
        "Steward": "Responsabile del Fondo",
        "Fulfillment": "Adempimento",
        "Discharge": "Estinzione",
        "Token": "Token",
        "Voucher": "Buono",
        "Wallet": "Portafoglio",
        "“Redeem”": "“Riscattare”",
        "“Retire voucher”": "“Ritiri il buono”",
        "“Credit limit”": "“Limite di credito”",
        "“Credit limits”": "“Limiti di credito”",
        "You": "Lei",
        "you": "lei",
        "User": "Utente",
        "Search": "Cerca",
        "Close search dialog": "Chiudi la finestra di ricerca",
        "Toggle detail view": "Attiva o disattiva la vista dettagliata",
        "Reset search": "Azzera la ricerca",
        "Navigate": "Naviga",
        "Select": "Seleziona",
        "Close": "Chiudi",
        "Reset": "Azzera",
        "Menu": "Menu",
        "On this page": "In questa pagina",
        "Previous": "Precedente",
        "Next": "Successivo",
        "Copy": "Copia",
        "Copied": "Copiato",
        "Skip to content": "Vai al contenuto",
        "Ask in ChatGPT": "Chiedi a ChatGPT",
        "Copy page for LLMs": "Copia la pagina per gli LLM",
        "Last updated:": "Ultimo aggiornamento:",
        "Code group": "Gruppo di codice",
        "Terminal": "Terminale",
        "File": "File",
        "No results for": "Nessun risultato per",
        "Top": "Inizio",
        "Scroll to top": "Torna all'inizio",
        "Page not found": "Pagina non trovata",
        "The page you were looking for could not be found.": "Impossibile trovare la pagina cercata.",
        "Go to home page": "Vai alla pagina iniziale",
        "Scroll horizontally to view the full diagram.": "Scorri orizzontalmente per vedere il diagramma completo.",
        "The diagram could not be rendered": "Non è stato possibile visualizzare il diagramma",
        "Convenience translation": "Prima traduzione per la revisione",
        "This translation is provided for convenience. The English Terms are the source text and control unless applicable law requires otherwise.": (
            "Questa traduzione è fornita per agevolare la lettura. I Termini in inglese "
            "sono il testo originale e prevalgono, salvo ove diversamente richiesto dalla legge applicabile."
        ),
        "Read the English Terms": "Leggi i Termini in inglese",
        "About this translation": "Informazioni su questa traduzione",
        "This is a translation of White Paper v0.8. The English source was published on 30 September 2026. This translation was published on 8 October 2026. English is the source text.": (
            "Questa è una prima traduzione del Libro bianco v0.8 (White Paper v0.8), "
            "preparata per la revisione. Il testo originale in inglese è stato pubblicato "
            "il 30 settembre 2026. Questa traduzione è stata preparata il 10 ottobre 2026. "
            "L'inglese è il testo originale."
        ),
        "Read the English source": "Leggi il testo originale in inglese",
        "The superseded v0.7 PDF is available in English only.": "Il PDF della versione v0.7, ormai superata, è disponibile solo in inglese.",
        "Email: `info@grassecon.org`": "E-mail: `info@grassecon.org`",
        "Version 0.7 PDF": "PDF della versione 0.7",
        "SDK requirements.": "Requisiti dell'SDK.",
    },
    "pt": {
        "cosmolocal.credit": "cosmolocal.credit",
        "Introduction": "Introdução",
        "Protocol": "Protocolo",
        "Governance": "Governação",
        "White Paper": "Livro Branco",
        "Getting started": "Começar",
        "Concepts and vocabulary": "Conceitos e vocabulário",
        "Example": "Exemplo",
        "History": "História",
        "Overview": "Visão geral",
        "Smart contracts": "Contratos inteligentes",
        "Network architecture": "Arquitetura da rede",
        "Governance mechanics": "Mecanismos de governação",
        "Terms of Service": "Termos de Serviço",
        "Executive summary": "Resumo executivo",
        "Commitment Pooling Protocol (CPP)": "Protocolo de Partilha de Compromissos (CPP)",
        "The accounting shift": "A mudança contabilística",
        "Fulfillment, discharge & exchange": "Cumprimento, quitação e troca",
        "Reusable forward-style collateral": "Garantia reutilizável de tipo forward",
        "From isolated Pools to a federated network": "De Fundos isolados a uma rede federada",
        "Proposed network liquidity & governance": "Proposta de liquidez e governação da rede",
        "Proposed governance assets": "Ativos de governação propostos",
        "Technical scope & growth": "Âmbito técnico e crescimento",
        "Proposed liquidity-program economics": "Economia proposta do programa de liquidez",
        "Comprehensive risk framework": "Quadro abrangente de riscos",
        "Proposed liquidity-program term sheet": "Resumo de condições do programa de liquidez proposto",
        "Glossary": "Glossário",
        "Proposed KPI specification": "Especificação proposta de KPI",
        "Roadmap": "Roteiro",
        "Values & evaluation template": "Modelo de valores e avaliação",
        "Legal & compliance note": "Nota jurídica e de conformidade",
        "Conclusion": "Conclusão",
        "Math box": "Quadro matemático",
        "Fee waterfall": "Distribuição de comissões",
        "KPI definitions": "Definições de KPI",
        "Launch parameters": "Parâmetros de lançamento",
        "Worked example": "Exemplo prático",
        "Dataroom checklist": "Lista de verificação da sala de dados",
        "1. Commitment Pooling Protocol (CPP)": "1. Protocolo de Partilha de Compromissos (CPP)",
        "2. The accounting shift": "2. A mudança contabilística",
        "3. Fulfillment, discharge & exchange": "3. Cumprimento, quitação e troca",
        "4. Reusable forward-style collateral": "4. Garantia reutilizável de tipo forward",
        "5. From isolated Pools to a federated network": "5. De Fundos isolados a uma rede federada",
        "6. Proposed network liquidity & governance": "6. Proposta de liquidez e governação da rede",
        "7. Proposed governance assets": "7. Ativos de governação propostos",
        "8. Technical scope & growth": "8. Âmbito técnico e crescimento",
        "9. Proposed liquidity-program economics": "9. Economia proposta do programa de liquidez",
        "10. Comprehensive risk framework": "10. Quadro abrangente de riscos",
        "11. Governance mechanics": "11. Mecanismos de governação",
        "12. Proposed liquidity-program term sheet": "12. Resumo de condições do programa de liquidez proposto",
        "13. Glossary": "13. Glossário",
        "14. Proposed KPI specification": "14. Especificação proposta de KPI",
        "15. Roadmap": "15. Roteiro",
        "16. Values & evaluation template": "16. Modelo de valores e avaliação",
        "17. Legal & compliance note": "17. Nota jurídica e de conformidade",
        "18. Conclusion": "18. Conclusão",
        "Appendix A. Math box": "Apêndice A. Quadro matemático",
        "Appendix B. Fee waterfall": "Apêndice B. Distribuição de comissões",
        "Appendix C. KPI definitions": "Apêndice C. Definições de KPI",
        "Appendix D. Launch parameters": "Apêndice D. Parâmetros de lançamento",
        "Appendix E. Worked example": "Apêndice E. Exemplo prático",
        "Appendix F. Dataroom checklist": "Apêndice F. Lista de verificação da sala de dados",
        "Issuer": "Emissor",
        "Holder": "Titular",
        "Steward": "Gestor do Fundo",
        "Fulfillment": "Cumprimento",
        "Discharge": "Quitação",
        "Token": "Token",
        "Voucher": "Vale",
        "Wallet": "Carteira",
        "“Redeem”": "“Resgatar”",
        "“Retire voucher”": "“Retirar vale”",
        "“Credit limit”": "“Limite de crédito”",
        "“Credit limits”": "“Limites de crédito”",
        "You": "Você",
        "you": "você",
        "User": "Utilizador",
        "Close search dialog": "Fechar caixa de diálogo de pesquisa",
        "Toggle detail view": "Alternar vista detalhada",
        "Reset search": "Limpar pesquisa",
        "Navigate": "Navegar",
        "Select": "Selecionar",
        "Close": "Fechar",
        "Reset": "Repor",
        "Menu": "Menu",
        "On this page": "Nesta página",
        "Previous": "Anterior",
        "Next": "Seguinte",
        "Copy": "Copiar",
        "Copied": "Copiado",
        "Skip to content": "Saltar para o conteúdo",
        "Ask in ChatGPT": "Perguntar no ChatGPT",
        "Copy page for LLMs": "Copiar página para LLMs",
        "Last updated:": "Última atualização:",
        "Code group": "Grupo de código",
        "Terminal": "Terminal",
        "File": "Ficheiro",
        "No results for": "Nenhum resultado para",
        "Top": "Topo",
        "Scroll to top": "Voltar ao topo",
        "Page not found": "Página não encontrada",
        "The page you were looking for could not be found.": (
            "Não foi possível encontrar a página que procurava."
        ),
        "Go to home page": "Ir para a página inicial",
        "Scroll horizontally to view the full diagram.": (
            "Desloque-se horizontalmente para ver o diagrama completo."
        ),
        "The diagram could not be rendered": "Não foi possível apresentar o diagrama",
        "Convenience translation": "Primeira tradução para revisão",
        "This translation is provided for convenience. The English Terms are the source text and control unless applicable law requires otherwise.": (
            "Esta tradução é fornecida para facilitar a leitura. Os Termos em inglês "
            "são o texto original e prevalecem, salvo se a lei aplicável exigir o contrário."
        ),
        "Read the English Terms": "Ler os Termos em inglês",
        "About this translation": "Sobre esta tradução",
        "This is a translation of White Paper v0.8. The English source was published on 30 September 2026. This translation was published on 8 October 2026. English is the source text.": (
            "Esta é uma primeira tradução do Livro Branco v0.8 (White Paper v0.8), "
            "preparada para revisão. O texto original em inglês foi publicado em 30 de "
            "setembro de 2026. Esta tradução foi preparada em 10 de outubro de 2026. "
            "O inglês é o texto original."
        ),
        "Read the English source": "Ler o texto original em inglês",
        "The superseded v0.7 PDF is available in English only.": (
            "O PDF da versão v0.7, já substituída, está disponível apenas em inglês."
        ),
        "Email: `info@grassecon.org`": "Correio eletrónico: `info@grassecon.org`",
        "Version 0.7 PDF": "PDF da versão 0.7",
        "SDK requirements.": "Requisitos do SDK.",
    },
    "es": {
        "cosmolocal.credit": "cosmolocal.credit",
        "“Redeem”": "“Canjear”",
        "“Retire voucher”": "“Retirar vale”",
        "“Credit limit”": "“Límite de crédito”",
        "“Credit limits”": "“Límites de crédito”",
        "You": "Usted",
        "Convenience translation": "Primera traducción para revisión",
        "This translation is provided for convenience. The English Terms are the source text and control unless applicable law requires otherwise.": (
            "Esta traducción se ofrece para facilitar la lectura. Las Condiciones en inglés "
            "son el texto original y prevalecen, salvo que la legislación aplicable exija lo contrario."
        ),
        "Read the English Terms": "Leer las Condiciones en inglés",
        "About this translation": "Acerca de esta traducción",
        "This is a translation of White Paper v0.8. The English source was published on 30 September 2026. This translation was published on 8 October 2026. English is the source text.": (
            "Esta es una primera traducción del Libro Blanco v0.8 (White Paper v0.8) "
            "preparada para revisión. El texto original en inglés se publicó el 30 de "
            "septiembre de 2026. Esta traducción se preparó el 9 de octubre de 2026. "
            "El inglés es el texto original."
        ),
        "Read the English source": "Leer el texto original en inglés",
        "The superseded v0.7 PDF is available in English only.": (
            "El PDF de la versión v0.7, ya sustituida, solo está disponible en inglés."
        ),
        "Email: `info@grassecon.org`": "Correo electrónico: `info@grassecon.org`",
        "Version 0.7 PDF": "PDF de la versión 0.7",
        "SDK requirements.": "Requisitos del SDK.",
    },
    "fr": {
        "Email: `info@grassecon.org`": "Adresse électronique : `info@grassecon.org`",
        "Version 0.7 PDF": "PDF de la version 0.7",
        "SDK requirements.": "Exigences du SDK.",
        "Current Protocol v1.1.0 Pool fees, additional protocol fees, and Pool token-balance caps remain governed by the deployed contracts and configuration, not these proposed values.": (
            "Les frais actuels des Bassins dans Protocol v1.1.0, les frais de protocole "
            "supplémentaires et les plafonds de solde de jetons des Bassins restent régis "
            "par les contrats déployés et leur configuration, et non par les valeurs proposées ici."
        ),
    }
}


@dataclass
class Protected:
    token: str
    source: str
    replacement: str


class NllbTranslator:
    def __init__(self, model: Path, threads: int) -> None:
        self.engine = ctranslate2.Translator(
            str(model),
            device="cpu",
            compute_type="int8",
            inter_threads=1,
            intra_threads=threads,
        )
        self.tokenizer = spm.SentencePieceProcessor(
            model_file=str(model / "sentencepiece.bpe.model")
        )

    def translate_many(
        self, texts: list[str], source: str, target: str, beam_size: int = 4
    ) -> list[str]:
        if not texts:
            return []
        unique_texts = list(dict.fromkeys(texts))
        tokenized = [
            [LANGUAGE_CODES[source]] + self.tokenizer.encode(text, out_type=str) + ["</s>"]
            for text in unique_texts
        ]
        results = self.engine.translate_batch(
            tokenized,
            target_prefix=[[LANGUAGE_CODES[target]]] * len(tokenized),
            beam_size=beam_size,
            max_batch_size=256,
            batch_type="tokens",
            max_decoding_length=192 if target == "dz" else 256,
            repetition_penalty=1.2 if target == "dz" else 1.1,
            no_repeat_ngram_size=3,
            replace_unknowns=True,
        )
        translated_unique = [
            self.tokenizer.decode(result.hypotheses[0][1:]).strip()
            for result in results
        ]
        translations = dict(strict_zip(unique_texts, translated_unique))
        return [translations[text] for text in texts]


class MadladTranslator:
    """Translate with a local MADLAD-400 CTranslate2 model.

    MADLAD uses target-language prompt tokens instead of NLLB source and target
    prefixes. Locale variants that share a model language, such as Flemish and
    Dutch or simplified and traditional Chinese, share the appropriate prompt.
    """

    LANGUAGE_TAGS = {
        "en": "en",
        "ar": "ar",
        "zh": "zh",
        "zh-Hant": "zh",
        "dz": "dz",
        "de": "de",
        "es": "es",
        "fil": "fil",
        "fr": "fr",
        "hi": "hi",
        "it": "it",
        "nl": "nl",
        "nl-BE": "nl",
        "pt": "pt",
        "sr": "sr",
        "sw": "sw",
        "uk": "uk",
    }

    def __init__(self, model: Path, threads: int) -> None:
        self.engine = ctranslate2.Translator(
            str(model),
            device="cpu",
            compute_type="int8",
            inter_threads=1,
            intra_threads=threads,
        )
        self.tokenizer = spm.SentencePieceProcessor(
            model_file=str(model / "spiece.model")
        )

    def translate_many(
        self, texts: list[str], source: str, target: str, beam_size: int = 4
    ) -> list[str]:
        if not texts:
            return []
        if source not in self.LANGUAGE_TAGS or target not in self.LANGUAGE_TAGS:
            raise ValueError(
                f"MADLAD translation is not configured for {source!r} -> {target!r}"
            )
        unique_texts = list(dict.fromkeys(texts))
        prompt = f"<2{self.LANGUAGE_TAGS[target]}> "
        tokenized = [
            self.tokenizer.encode(prompt + text, out_type=str)
            for text in unique_texts
        ]
        results = self.engine.translate_batch(
            tokenized,
            # Controlled reconciliation requests a wider beam for the forward
            # draft and a greedy pass for independent back-translation. Honor
            # the caller so lower-resource languages can trade extra runtime
            # for a clearer candidate without changing the cached model.
            beam_size=beam_size,
            # CTranslate2 interprets this value as tokens because batch_type is
            # "tokens". A 128-token ceiling serialized nearly every policy
            # sentence; 4096 keeps the 3B int8 model inside ordinary maintainer
            # memory while using the available CPU cores effectively.
            max_batch_size=4096,
            batch_type="tokens",
            max_decoding_length=256,
            repetition_penalty=1.1,
            no_repeat_ngram_size=3,
            replace_unknowns=True,
        )
        translated_unique = [
            self.tokenizer.decode(result.hypotheses[0]).strip()
            for result in results
        ]
        translations = dict(strict_zip(unique_texts, translated_unique))
        return [translations[text] for text in texts]


class MarianPairTranslator:
    """Translate one locale with dedicated forward and backward Marian models."""

    def __init__(
        self, forward_model: Path, backward_model: Path, locale: str, threads: int
    ) -> None:
        self.locale = locale
        self.forward = ctranslate2.Translator(
            str(forward_model),
            device="cpu",
            compute_type="int8",
            inter_threads=1,
            intra_threads=threads,
        )
        self.backward = ctranslate2.Translator(
            str(backward_model),
            device="cpu",
            compute_type="int8",
            inter_threads=1,
            intra_threads=threads,
        )
        self.forward_source = spm.SentencePieceProcessor(
            model_file=str(forward_model / "source.spm")
        )
        self.forward_target = spm.SentencePieceProcessor(
            model_file=str(forward_model / "target.spm")
        )
        self.backward_source = spm.SentencePieceProcessor(
            model_file=str(backward_model / "source.spm")
        )
        self.backward_target = spm.SentencePieceProcessor(
            model_file=str(backward_model / "target.spm")
        )
        # split_long only needs a source tokenizer with an encode method.
        self.tokenizer = self.forward_source

    def translate_many(
        self, texts: list[str], source: str, target: str, beam_size: int = 4
    ) -> list[str]:
        if not texts:
            return []
        if source == "en" and target == self.locale:
            engine = self.forward
            source_tokenizer = self.forward_source
            target_tokenizer = self.forward_target
        elif source == self.locale and target == "en":
            engine = self.backward
            source_tokenizer = self.backward_source
            target_tokenizer = self.backward_target
        else:
            raise ValueError(f"Unsupported Marian direction: {source} -> {target}")

        unique_texts = list(dict.fromkeys(texts))
        tokenized = [
            source_tokenizer.encode(text, out_type=str) + ["</s>"]
            for text in unique_texts
        ]
        results = engine.translate_batch(
            tokenized,
            beam_size=beam_size,
            max_batch_size=256,
            batch_type="tokens",
            max_decoding_length=512,
            replace_unknowns=True,
        )
        translated_unique = [
            target_tokenizer.decode(result.hypotheses[0]).strip()
            for result in results
        ]
        translations = dict(strict_zip(unique_texts, translated_unique))
        return [translations[text] for text in texts]


class CachedTranslator:
    def __init__(
        self,
        translator: NllbTranslator | MadladTranslator | MarianPairTranslator,
        path: Path,
        batch_size: int = 128,
    ) -> None:
        self.translator = translator
        self.tokenizer = translator.tokenizer
        self.path = path
        self.batch_size = batch_size
        self.cache: dict[str, str] = (
            json.loads(path.read_text()) if path.exists() else {}
        )

    @staticmethod
    def key(text: str, source: str, target: str, beam_size: int) -> str:
        return digest(
            json.dumps(
                [source, target, beam_size, text],
                ensure_ascii=False,
                separators=(",", ":"),
            )
        )

    def translate_many(
        self, texts: list[str], source: str, target: str, beam_size: int = 4
    ) -> list[str]:
        unique_texts = list(dict.fromkeys(texts))
        missing = [
            text
            for text in unique_texts
            if self.key(text, source, target, beam_size) not in self.cache
        ]
        for start in range(0, len(missing), self.batch_size):
            batch = missing[start : start + self.batch_size]
            translated = self.translator.translate_many(
                batch, source, target, beam_size=beam_size
            )
            for text, result in strict_zip(batch, translated):
                self.cache[self.key(text, source, target, beam_size)] = result
            self.path.write_text(
                json.dumps(self.cache, ensure_ascii=False, separators=(",", ":"))
            )
            print(
                f"cached {source}->{target} batch "
                f"{min(start + len(batch), len(missing))}/{len(missing)}",
                flush=True,
            )
        return [
            self.cache[self.key(text, source, target, beam_size)] for text in texts
        ]


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def english_sources() -> list[Path]:
    sources: list[Path] = []
    for section in ["introduction", "protocol", "governance", "white-paper"]:
        sources.extend(
            path
            for path in sorted((PAGES / section).glob("*"))
            if path.suffix in {".md", ".mdx"}
        )
    return sources


def route_for(path: Path) -> str:
    relative = path.relative_to(PAGES).with_suffix("").as_posix()
    return "/" + (remove_suffix(relative, "/index") or "")


def protect_text(
    value: str,
    locale: str,
    canonical_terms: dict[str, str],
    app_glossary: dict[str, dict[str, str]],
    *,
    protect_names: bool = True,
) -> tuple[str, list[Protected]]:
    protected: list[Protected] = []

    def store(
        source: str,
        replacement: str | None = None,
        _token_hint: str | None = None,
    ) -> str:
        # MADLAD preserves compact bracketed numbers far more reliably than
        # mixed-case word or XML sentinels.  The previous ``XxOpaque…Xx`` form
        # was sometimes interpreted as prose, moved into adjacent words, or
        # echoed with a translated phrase.  That produced duplicated and
        # malformed policy sentences even when the unprotected translation was
        # fluent.
        token = f"〔{len(protected)}〕"
        protected.append(
            Protected(token, source, replacement if replacement is not None else source)
        )
        return token

    if protect_names:
        for name in sorted(UNCHANGED_NAMES, key=len, reverse=True):
            pattern = rf"(?<![\w]){re.escape(name)}(?![\w])"
            value = re.sub(
                pattern,
                lambda match: store(match.group(0), match.group(0)),
                value,
            )

    # Multi-word canonical concepts are safe to protect as complete units. Single
    # words need sentence context so French articles, contractions and agreement
    # remain grammatical; those are normalized after translation instead.
    glossary = canonical_terms
    for source, replacement in sorted(glossary.items(), key=lambda item: len(item[0]), reverse=True):
        pattern = rf"(?<![\w]){re.escape(source)}(?![\w])"
        value = re.sub(
            pattern,
            lambda match, target=replacement: store(match.group(0), target),
            value,
            flags=re.IGNORECASE,
        )

    patterns = [
        r"\*\*[^*\n]*(?:=|≈|−|≤|≥)[^*\n]*\*\*",
        r"__",
        r"`[^`\n]+`",
        r"(?<=\])\([^\n)]*\)",
        r"https?://[^\s)>]+",
        r"mailto:[^\s)>]+",
        r"<[^>]+>",
        # Policy drafts keep full sentence context for better legal prose. Keep
        # Markdown delimiters opaque so the model cannot turn links or emphasis
        # into full-width or translated punctuation while translating a line.
        r"(?<!\\)!\[",
        r"(?<!\\)\[",
        r"(?<!\\)\]",
        r"\*\*",
        r"\$[^$\n]+\$",
        r"\\\([^\n]+?\\\)",
        r"\{[^{}\n]+\}",
        r"\b0x[a-fA-F0-9]+\b",
        r"\b\d+(?:\.\d+)+(?:-[A-Za-z0-9.]+)?\b",
        r"\b[a-z]+(?:[A-Z][A-Za-z0-9]*)+\b",
    ]
    for pattern in patterns:
        value = re.sub(pattern, lambda match: store(match.group(0)), value)
    return value, protected


def restore_text(value: str, protected: list[Protected]) -> str:
    for item in reversed(protected):
        token_pattern = re.escape(item.token)
        if item.token.startswith("〔"):
            token_id = re.search(r"\d+", item.token)
            if token_id is None:
                raise ValueError(f"Invalid protected token: {item.token}")
            # The model occasionally substitutes equivalent full-width square
            # brackets.  Accept that harmless glyph variant while requiring the
            # exact placeholder number.
            token_pattern = rf"[〔［]\s*{token_id.group(0)}\s*[〕］]"
        token_match = re.search(token_pattern, value, flags=re.IGNORECASE)
        if not token_match:
            if item.replacement in value:
                continue
            raise ValueError(
                f"Translation dropped protected token {item.token}: {item.source}; output={value!r}"
            )
        value = re.sub(
            token_pattern,
            lambda _match, replacement=item.replacement: replacement,
            value,
            flags=re.IGNORECASE,
        )
    return value


def normalize_translation(source: str, value: str, locale: str) -> str:
    if locale == "fil":
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "Protokol", value)
        value = value.replace("Redeem”", "Tubusin”")
        value = re.sub(r"\btagapagbigay\b", "tagapag-isyu", value, flags=re.IGNORECASE)
        if re.search(r"\bissuer", source, flags=re.IGNORECASE):
            value = re.sub(r"\bissuer\b", "tagapag-isyu", value, flags=re.IGNORECASE)
        if re.search(r"\bholder", source, flags=re.IGNORECASE):
            value = re.sub(r"\bholder\b", "may hawak", value, flags=re.IGNORECASE)
        return value

    if locale == "ar":
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "البروتوكول", value)
        value = value.replace("Redeem”", "«استرداد»")
        value = value.replace("Retire voucher”", "«سحب القسيمة من التداول»")
        value = value.replace("Credit limit”", "«حد الائتمان»")
        value = value.replace("Credit limits”", "«حدود الائتمان»")
        value = value.replace("لا أعرف.", "")
        value = value.replace("هذا كل شيء.", "")
        value = re.sub(r"بركة السباحة|حمام السباحة", "الصندوق", value)
        value = re.sub(r"\bPools\b", "الصناديق", value, flags=re.IGNORECASE)
        value = re.sub(r"\bPool\b", "الصندوق", value, flags=re.IGNORECASE)
        if re.search(r"\bissuer", source, flags=re.IGNORECASE):
            value = value.replace("المُصدر", "الجهة المصدرة")
            value = value.replace("المصدر", "الجهة المصدرة")
        if re.search(r"\bholder", source, flags=re.IGNORECASE):
            value = value.replace("صاحب الرمز", "حامل الرمز")
            value = value.replace("صاحب القسيمة", "حامل القسيمة")
        if re.search(r"\bdischarge", source, flags=re.IGNORECASE):
            value = value.replace("التصريف", "الإبراء")
            value = value.replace("الإفراج", "الإبراء")
        if re.search(r"\bredemption", source, flags=re.IGNORECASE):
            value = value.replace("الفداء", "الاسترداد")
        if re.search(r"\boffering", source, flags=re.IGNORECASE):
            value = value.replace("المردود", "العرض")
            value = value.replace("العائد", "العرض")
        return value

    if locale == "sr":
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "Протокол", value)
        value = value.replace("cosmolocal.кредит", "cosmolocal.credit")
        value = value.replace("Redeem”", "„Искористи“")
        value = value.replace("Retire voucher”", "„Повуци ваучер“")
        value = value.replace("Credit limit”", "„Кредитни лимит“")
        value = value.replace("Credit limits”", "„Кредитни лимити“")
        value = value.replace("Не знам.", "")
        value = value.replace("То је све.", "")
        value = re.sub(r"\bбазенима\b", "Тржницама", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбазена\b", "Тржница", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбазени\b", "Тржнице", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбазену\b", "Тржници", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбазеном\b", "Тржницом", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбазен\b", "Тржница", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpools\b", "Тржнице", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpool\b", "Тржница", value, flags=re.IGNORECASE)
        value = re.sub(r"\bмрежни rake\b", "удео мреже", value, flags=re.IGNORECASE)
        value = re.sub(r"\brake мреже\b", "удео мреже", value, flags=re.IGNORECASE)
        if re.search(r"\bissuer", source, flags=re.IGNORECASE):
            value = re.sub(r"\bиздавачима\b", "издаваоцима", value, flags=re.IGNORECASE)
            value = re.sub(r"\bиздавача\b", "издаваоца", value, flags=re.IGNORECASE)
            value = re.sub(r"\bиздавачу\b", "издаваоцу", value, flags=re.IGNORECASE)
            value = re.sub(r"\bиздавач\b", "издавалац", value, flags=re.IGNORECASE)
        if re.search(r"\bholder", source, flags=re.IGNORECASE):
            value = re.sub(r"\bдржаоцима\b", "имаоцима", value, flags=re.IGNORECASE)
            value = re.sub(r"\bдржаоца\b", "имаоца", value, flags=re.IGNORECASE)
            value = re.sub(r"\bдржалац\b", "ималац", value, flags=re.IGNORECASE)
        if re.search(r"\bdischarge\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bиспуштање\b", "раздужење", value, flags=re.IGNORECASE)
            value = re.sub(r"\bпражњење\b", "раздужење", value, flags=re.IGNORECASE)
        if re.search(r"\bredemption\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bоткуп\b", "искоришћење", value, flags=re.IGNORECASE)
            value = re.sub(r"\bпредстављање за искоришћење\b", "подношење ради искоришћења", value, flags=re.IGNORECASE)
        if re.search(r"\boffering", source, flags=re.IGNORECASE):
            value = re.sub(r"\bпринос\b", "понуда", value, flags=re.IGNORECASE)
        if re.search(r"\bvouchers\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bvouchers?\b", "ваучери", value, flags=re.IGNORECASE)
        elif re.search(r"\bvoucher\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bvoucher\b", "ваучер", value, flags=re.IGNORECASE)
        return value

    if locale == "uk":
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "Протокол", value)
        value = value.replace("cosmolocal.кредит", "cosmolocal.credit")
        value = value.replace("Redeem”", "«Погасити»")
        value = value.replace("Retire voucher”", "«Вивести ваучер з обігу»")
        value = value.replace("Credit limit”", "«Кредитний ліміт»")
        value = value.replace("Credit limits”", "«Кредитні ліміти»")
        value = value.replace("Я не знаю.", "")
        value = value.replace("Це все.", "")
        value = re.sub(r"\bбасейнами\b", "Пулами", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбасейнах\b", "Пулах", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбасейнів\b", "Пулів", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбасейнам\b", "Пулам", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбасейни\b", "Пули", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбасейном\b", "Пулом", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбасейну\b", "Пулу", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбасейні\b", "Пулі", value, flags=re.IGNORECASE)
        value = re.sub(r"\bбасейн\b", "Пул", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpools\b", "Пули", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpool\b", "Пул", value, flags=re.IGNORECASE)
        value = re.sub(r"\bмережевий rake\b", "частка мережі", value, flags=re.IGNORECASE)
        value = re.sub(r"\brake мережі\b", "частка мережі", value, flags=re.IGNORECASE)
        if re.search(r"\bissuer", source, flags=re.IGNORECASE):
            value = re.sub(r"\bвидавцями\b", "емітентами", value, flags=re.IGNORECASE)
            value = re.sub(r"\bвидавців\b", "емітентів", value, flags=re.IGNORECASE)
            value = re.sub(r"\bвидавцю\b", "емітенту", value, flags=re.IGNORECASE)
            value = re.sub(r"\bвидавця\b", "емітента", value, flags=re.IGNORECASE)
            value = re.sub(r"\bвидавець\b", "емітент", value, flags=re.IGNORECASE)
        if re.search(r"\bholder", source, flags=re.IGNORECASE):
            value = re.sub(r"\bдержателями\b", "власниками", value, flags=re.IGNORECASE)
            value = re.sub(r"\bдержателів\b", "власників", value, flags=re.IGNORECASE)
            value = re.sub(r"\bдержателю\b", "власнику", value, flags=re.IGNORECASE)
            value = re.sub(r"\bдержателя\b", "власника", value, flags=re.IGNORECASE)
            value = re.sub(r"\bдержатель\b", "власник", value, flags=re.IGNORECASE)
        if re.search(r"\bdischarge\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bрозрядження\b", "списання", value, flags=re.IGNORECASE)
            value = re.sub(r"\bзвільнення\b", "списання", value, flags=re.IGNORECASE)
        if re.search(r"\bredemption\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bвикупу\b", "погашення", value, flags=re.IGNORECASE)
            value = re.sub(r"\bвикуп\b", "погашення", value, flags=re.IGNORECASE)
            value = re.sub(
                r"\bпрезентація для погашення\b",
                "пред’явлення для погашення",
                value,
                flags=re.IGNORECASE,
            )
        if re.search(r"\boffering", source, flags=re.IGNORECASE):
            value = re.sub(r"\bпринесення\b", "пропозиція", value, flags=re.IGNORECASE)
        if re.search(r"\bvouchers\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bvouchers?\b", "ваучери", value, flags=re.IGNORECASE)
        elif re.search(r"\bvoucher\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bvoucher\b", "ваучер", value, flags=re.IGNORECASE)
        return value

    if locale == "de":
        def pool_term(match: re.Match[str]) -> str:
            term = "Fonds"
            return term if match.group(0)[0].isupper() else term.lower()

        value = re.sub(r"\bpools?\b", pool_term, value, flags=re.IGNORECASE)
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "Protokoll", value)
        value = value.replace("cosmolocal.Kredit", "cosmolocal.credit")
        value = value.replace("cosmolocal.credit.", "cosmolocal.credit.")
        value = value.replace("Redeem”", "„Einlösen“")
        value = value.replace("Retire voucher”", "„Gutschein stilllegen“")
        value = value.replace("Credit limit”", "„Kreditlimit“")
        value = value.replace("Credit limits”", "„Kreditlimits“")
        value = value.replace("Das ist der Fall.", "")
        value = value.replace("Das ist alles.", "")
        value = value.replace("Sieben.", "")
        value = re.sub(r"\bSchwimmbädern\b", "Fonds", value, flags=re.IGNORECASE)
        value = re.sub(r"\bSchwimmbäder\b", "Fonds", value, flags=re.IGNORECASE)
        value = re.sub(r"\bSchwimmbades\b", "Fonds", value, flags=re.IGNORECASE)
        value = re.sub(r"\bSchwimmbad\b", "Fonds", value, flags=re.IGNORECASE)
        value = re.sub(r"\bPoolen\b", "Fonds", value, flags=re.IGNORECASE)
        value = re.sub(r"\bPool\b", "Fonds", value, flags=re.IGNORECASE)
        value = re.sub(r"\bAngebotseinträge\b", "Angebote", value, flags=re.IGNORECASE)
        value = re.sub(r"\bAngebotsdatensätze\b", "Angebote", value, flags=re.IGNORECASE)
        value = re.sub(r"\bOffering records\b", "Angebote", value, flags=re.IGNORECASE)
        value = re.sub(r"\bNetzwerk-Rake\b", "Netzwerkanteil", value, flags=re.IGNORECASE)
        value = re.sub(r"\bNetzwerkrechen\b", "Netzwerkanteil", value, flags=re.IGNORECASE)
        value = re.sub(r"\bRake des Netzwerks\b", "Netzwerkanteil", value, flags=re.IGNORECASE)
        value = re.sub(r"\bInhaberinnen und Inhaber\b", "Inhaber", value, flags=re.IGNORECASE)
        if re.search(r"\bdischarge\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bEntlastung\b", "Ausbuchung", value, flags=re.IGNORECASE)
            value = re.sub(r"\bEntladung\b", "Ausbuchung", value, flags=re.IGNORECASE)
        if re.search(r"\bredemption\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bRücknahme\b", "Einlösung", value, flags=re.IGNORECASE)
            value = re.sub(r"\bEinlösungsvorlage\b", "Vorlage zur Einlösung", value, flags=re.IGNORECASE)
            value = re.sub(r"\bVorlage für die Einlösung\b", "Vorlage zur Einlösung", value, flags=re.IGNORECASE)
        if re.search(r"\bholder", source, flags=re.IGNORECASE):
            value = re.sub(r"\bHalterinnen und Halter\b", "Inhaber", value, flags=re.IGNORECASE)
            value = re.sub(r"\bHalter\b", "Inhaber", value, flags=re.IGNORECASE)
        if re.search(r"\bvouchers\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:Coupons|Kupons|Voucher)\b", "Gutscheine", value, flags=re.IGNORECASE)
        elif re.search(r"\bvoucher\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:Coupon|Kupon|Voucher)\b", "Gutschein", value, flags=re.IGNORECASE)
        return value

    if locale == "it":
        def pool_term(match: re.Match[str]) -> str:
            term = "Fondi" if match.group(0).lower().endswith("s") else "Fondo"
            return term if match.group(0)[0].isupper() else term.lower()

        value = re.sub(r"\bpools?\b", pool_term, value, flags=re.IGNORECASE)
        value = re.sub(r"(?<!CLC )\bApp\b", "app", value)
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "protocollo", value)
        value = value.replace("- Sì , certo .", ".")
        value = value.replace("- Sì, certo.", ".")
        value = value.replace("- Si ' .", ".")
        value = value.replace("- Si'.", ".")
        value = value.replace("cosmolocal.crédito", "cosmolocal.credit")
        value = value.replace("Redeem”", "“Riscattare”")
        value = value.replace("Retire voucher”", "“Ritiri il buono”")
        value = value.replace("Voucher di pensione", "“Ritiri il buono”")
        value = value.replace("Limite di credito”", "“Limite di credito”")
        value = value.replace("Tenitore", "Titolare")
        value = value.replace("Tenitori", "Titolari")
        value = value.replace("Raccoglienza delle tasse", "Riscossione delle commissioni")
        value = value.replace("rake di rete", "quota di rete")
        value = value.replace("Rake di rete", "Quota di rete")
        value = re.sub(r"\bdelle piscine\b", "dei Fondi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bdella piscina\b", "del Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\balle piscine\b", "ai Fondi", value, flags=re.IGNORECASE)
        value = re.sub(r"\balla piscina\b", "al Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\ble piscine\b", "i Fondi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bla piscina\b", "il Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\buna piscina\b", "un Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpiscine\b", "Fondi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpiscina\b", "Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\buna Fondo\b", "un Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bla Fondo\b", "il Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bdella Fondo\b", "del Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\balla Fondo\b", "al Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\ble Fondi\b", "i Fondi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bdelle Fondi\b", "dei Fondi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bResponsabile dei Fondi\b", "Responsabile del Fondo", value)
        value = re.sub(r"\bResponsabili del Fondo\b", "Responsabili dei Fondi", value)
        value = re.sub(r"\bIl app\b", "L'app", value)
        value = re.sub(r"\bil app\b", "l'app", value)
        value = re.sub(r"\bLa app\b", "L'app", value)
        value = re.sub(r"\bla app\b", "l'app", value)
        value = value.replace("l' app", "l'app").replace("L' app", "L'app")
        value = value.replace("l' CLC App", "la CLC App")
        value = re.sub(r"\bmeccaniche\b", "meccanismi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bdiscarico\b", "estinzione", value, flags=re.IGNORECASE)
        value = re.sub(r"\bscarico\b", "estinzione", value, flags=re.IGNORECASE)
        value = re.sub(r"\bdiscarica\b", "estinzione", value, flags=re.IGNORECASE)
        if re.search(r"\bcurrent\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bcorrente\b", "attuale", value, flags=re.IGNORECASE)
        if re.search(r"\bredemption\b", source, flags=re.IGNORECASE):
            value = re.sub(
                r"\bpresentazione della redenzione\b",
                "presentazione per il riscatto",
                value,
                flags=re.IGNORECASE,
            )
            value = re.sub(r"\breden[zt]ione\b", "riscatto", value, flags=re.IGNORECASE)
        if re.search(r"\bvouchers\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bvouchers?\b", "buoni", value, flags=re.IGNORECASE)
        elif re.search(r"\bvoucher\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bvoucher\b", "buono", value, flags=re.IGNORECASE)
        return value

    if locale == "pt":
        def pool_term(match: re.Match[str]) -> str:
            term = "Fundos" if match.group(0).lower().endswith("s") else "Fundo"
            return term if match.group(0)[0].isupper() else term.lower()

        value = re.sub(r"\bpools?\b", pool_term, value, flags=re.IGNORECASE)
        if re.search(r"\bpools?\b", source, flags=re.IGNORECASE):
            value = re.sub(
                r"\bgrupos\b",
                "Fundos",
                value,
                flags=re.IGNORECASE,
            )
            value = re.sub(
                r"\bgrupo\b",
                "Fundo",
                value,
                flags=re.IGNORECASE,
            )
        value = re.sub(r"(?<!CLC )\bApp\b", "aplicação", value)
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "protocolo", value)
        value = value.replace("- Não .", ".")
        value = value.replace("-; Não", "; não")
        value = value.replace("CLC-;", "CLC;")
        value = value.replace("CPP-;", "CPP;")
        value = re.sub(r"\b(CLC|CPP)-(?=\s)", r"\1", value)
        value = value.replace("cosmolocal.crédito", "cosmolocal.credit")
        value = value.replace("Redeem”", "“Resgatar”")
        value = value.replace("Retire voucher”", "“Retirar vale”")
        value = value.replace("Limite de crédito”", "“Limite de crédito”")
        value = value.replace("ancinho da rede", "comissão de rede")
        value = value.replace("rake da rede", "comissão de rede")
        value = value.replace("rede de ancinho", "comissão de rede")
        value = re.sub(
            r"\b(?:rasto|rastreamento|rack) d[ae] rede\b",
            "comissão de rede",
            value,
            flags=re.IGNORECASE,
        )
        value = re.sub(r"\baplicativos\b", "aplicações", value, flags=re.IGNORECASE)
        value = re.sub(r"\baplicativo\b", "aplicação", value, flags=re.IGNORECASE)
        value = re.sub(r"\bO aplicação\b", "A aplicação", value)
        value = re.sub(r"\bo aplicação\b", "a aplicação", value)
        value = re.sub(r"\bum aplicação\b", "uma aplicação", value, flags=re.IGNORECASE)
        value = re.sub(r"\bdo aplicação\b", "da aplicação", value, flags=re.IGNORECASE)
        value = re.sub(r"\bno aplicação\b", "na aplicação", value, flags=re.IGNORECASE)
        value = re.sub(r"\bao aplicação\b", "à aplicação", value, flags=re.IGNORECASE)
        value = re.sub(r"\bos aplicações\b", "as aplicações", value, flags=re.IGNORECASE)
        value = re.sub(r"\bdos aplicações\b", "das aplicações", value, flags=re.IGNORECASE)
        value = re.sub(
            r"\baplicação web progressivo\b",
            "aplicação web progressiva",
            value,
            flags=re.IGNORECASE,
        )
        value = value.replace("aplicação's", "aplicação")
        value = re.sub(r"\bgovernança\b", "governação", value, flags=re.IGNORECASE)
        value = re.sub(r"\bmecânicas\b", "mecanismos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bconceptos\b", "conceitos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bcotizações\b", "cotações", value, flags=re.IGNORECASE)
        value = re.sub(r"\bcotização\b", "cotação", value, flags=re.IGNORECASE)
        value = re.sub(r"\bcuratividade\b", "curadoria", value, flags=re.IGNORECASE)
        value = re.sub(
            r"\bagregação de compromissos\b",
            "partilha de compromissos",
            value,
            flags=re.IGNORECASE,
        )
        value = re.sub(r"\bimplantação\b", "implementação", value, flags=re.IGNORECASE)
        value = re.sub(r"\bimplantações\b", "implementações", value, flags=re.IGNORECASE)
        if re.search(r"\bcurrent\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bcorrente\b", "atual", value, flags=re.IGNORECASE)
        if re.search(r"\bdischarge\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bdescarga\b", "quitação", value, flags=re.IGNORECASE)
        if re.search(r"\bredemption\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bredenção\b", "resgate", value, flags=re.IGNORECASE)
            value = re.sub(r"\bpresentação\b", "apresentação", value, flags=re.IGNORECASE)
        if re.search(r"\bissuer\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bemitentes\b", "emissores", value, flags=re.IGNORECASE)
            value = re.sub(r"\bemitente\b", "emissor", value, flags=re.IGNORECASE)
        value = re.sub(r"\bFundos governadas\b", "Fundos governados", value)
        value = re.sub(r"\buma Fundo\b", "um Fundo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bA Fundo\b", "O Fundo", value)
        value = re.sub(r"\ba Fundo\b", "o Fundo", value)
        value = re.sub(r"\bUm Oferta\b", "Uma Oferta", value)
        value = re.sub(r"\bA token\b", "O token", value)
        value = re.sub(r"\buma token\b", "um token", value, flags=re.IGNORECASE)
        value = value.replace("““Limite de crédito”", "“Limite de crédito”")
        value = re.sub(r"\bde piscinas\b", "de Fundos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bdas piscinas\b", "dos Fundos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bda piscina\b", "do Fundo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bàs piscinas\b", "aos Fundos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bà piscina\b", "ao Fundo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bas piscinas\b", "os Fundos", value, flags=re.IGNORECASE)
        value = re.sub(r"\ba piscina\b", "o Fundo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bumas piscinas\b", "uns Fundos", value, flags=re.IGNORECASE)
        value = re.sub(r"\buma piscina\b", "um Fundo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpiscinas\b", "Fundos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpiscina\b", "Fundo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bmicro\s+Fundos\b", "microfundos", value, flags=re.IGNORECASE)
        value = re.sub(r"\b(?:cupons|cupões)\b", "vales", value, flags=re.IGNORECASE)
        value = re.sub(r"\b(?:cupom|cupão)\b", "vale", value, flags=re.IGNORECASE)
        if re.search(r"\bvouchers\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bvouchers?\b", "vales", value, flags=re.IGNORECASE)
        elif re.search(r"\bvoucher\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bvoucher\b", "vale", value, flags=re.IGNORECASE)
        return value

    if locale == "es":
        def pool_term(match: re.Match[str]) -> str:
            term = "Fondos" if match.group(0).lower().endswith("s") else "Fondo"
            return term if match.group(0)[0].isupper() else term.lower()

        value = re.sub(r"\bpools?\b", pool_term, value, flags=re.IGNORECASE)
        value = re.sub(r"(?<!CLC )\bApp\b", "aplicación", value)
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "protocolo", value)
        value = value.replace("¿ Qué es eso ?", "").replace("¿Qué es eso?", "")
        value = value.replace("cosmolocal.crédito", "cosmolocal.credit")
        value = value.replace("Redeem”", "“Canjear”")
        value = value.replace("Buchón de jubilación”", "“Retirar vale”")
        value = value.replace("Limite de crédito”", "“Límite de crédito”")
        value = value.replace("Taxa", "Tasa")
        value = value.replace("rayo de la red", "comisión de red")
        value = value.replace("racha de red", "comisión de red")
        value = value.replace("Rastreado de red", "Comisión de red")
        value = value.replace("red de lotes", "compensación por lotes")
        value = re.sub(r"\bde las piscinas\b", "de los Fondos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bde la piscina\b", "del Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\ba las piscinas\b", "a los Fondos", value, flags=re.IGNORECASE)
        value = re.sub(r"\ba la piscina\b", "al Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\blas piscinas\b", "los Fondos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bla piscina\b", "el Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bunas piscinas\b", "unos Fondos", value, flags=re.IGNORECASE)
        value = re.sub(r"\buna piscina\b", "un Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpiscinas\b", "Fondos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpiscina\b", "Fondo", value, flags=re.IGNORECASE)
        value = re.sub(r"\bmicro\s+Fondos\b", "microfondos", value, flags=re.IGNORECASE)
        value = re.sub(r"\bcupones\b", "vales", value, flags=re.IGNORECASE)
        value = re.sub(r"\bcupón\b", "vale", value, flags=re.IGNORECASE)
        value = re.sub(r"\bofrendas\b", "Ofertas", value, flags=re.IGNORECASE)
        value = re.sub(r"\bofrenda\b", "Oferta", value, flags=re.IGNORECASE)
        if re.search(r"\bvouchers\b", source, flags=re.IGNORECASE):
            value = re.sub(
                r"\b(?:bonos|cupones|vouchers?)\b",
                "vales",
                value,
                flags=re.IGNORECASE,
            )
        elif re.search(r"\bvoucher\b", source, flags=re.IGNORECASE):
            value = re.sub(
                r"\b(?:bono|cupón|voucher)\b",
                "vale",
                value,
                flags=re.IGNORECASE,
            )
        return value

    if locale == "sw":
        def pool_term(match: re.Match[str]) -> str:
            term = "Vikundi" if match.group(0).lower().endswith("s") else "Kikundi"
            return term if match.group(0)[0].isupper() else term.lower()

        value = re.sub(r"\bpools?\b", pool_term, value, flags=re.IGNORECASE)
        value = re.sub(r"(?<!CLC )\bApp\b", "programu", value)
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "itifaki", value)
        value = value.replace("cosmolocal.crediti", "cosmolocal.credit")
        value = value.replace("Redeem”", "“Komboa”")
        value = value.replace("Retire voucher”", "“Staafisha vocha”")
        value = value.replace("Credit limit”", "“Kikomo cha mkopo”")
        value = re.sub(r"\b(?:mabwawa|pools)\b", "Vikundi", value, flags=re.IGNORECASE)
        value = re.sub(r"\b(?:bwawa|dimbwi|puli|pool)\b", "Kikundi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bvikundi vya kujitolea\b", "Vikundi vya Ahadi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bkikundi cha kujitolea\b", "Kikundi cha Ahadi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bmhudumu wa kikundi\b", "Msimamizi wa Kikundi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bmsimamizi wa dimbwi\b", "Msimamizi wa Kikundi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bmsimamizi wa bwawa\b", "Msimamizi wa Kikundi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bmkoba wa fedha\b", "Mkoba", value, flags=re.IGNORECASE)
        if re.search(r"\bvouchers\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:vouchers?|kuponi)\b", "vocha", value, flags=re.IGNORECASE)
        elif re.search(r"\bvoucher\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:voucher|kuponi)\b", "vocha", value, flags=re.IGNORECASE)
        if re.search(r"\bissuer\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:mchapishaji|mtoaji wa fedha)\b", "Mtoaji", value, flags=re.IGNORECASE)
        if re.search(r"\bfulfillment\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:utimizo|utimilifu)\b", "utekelezaji", value, flags=re.IGNORECASE)
        if re.search(r"\bdischarge\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:kuachiliwa|kutolewa|kutokwa)\b", "ukomo", value, flags=re.IGNORECASE)
        if re.search(r"\bredemption\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bukombozi wa sasa\b", "uwasilishaji kwa ukombozi", value, flags=re.IGNORECASE)
        value = re.sub(r"\bnetwork rake\b", "sehemu ya mtandao", value, flags=re.IGNORECASE)
        return value

    if locale == "dz":
        value = value.replace("ཆུ་རྫིང", "མཉམ་སྤྱོད་དངུལ་ཁུངས")
        value = value.replace("退休券", "འཛིན་ཤོག་ལག་ལེན་ལས་བཏོན།")
        value = value.replace("သီးခြား", "སོ་སོར་སྦེ་")
        value = value.replace("အောက်", "འོག་ལུ་")
        value = value.replace("အက်ཏོམ", "atomic")
        value = value.replace("ဒီဇိုင်း", "བཟོ་བཀོད")
        value = value.replace("မှု၊", "བྱ་བ།")
        value = value.replace("ခြင်း၊", "བྱ་བ།")
        value = value.replace("कर्ता", "མཁོ་སྤྲོད་མི")
        return value

    if locale in {"nl", "nl-BE"}:
        def pool_term(match: re.Match[str]) -> str:
            term = "Fondsen" if match.group(0).lower().endswith("s") else "Fonds"
            return term if match.group(0)[0].isupper() else term.lower()

        value = re.sub(r"\bpools?\b", pool_term, value, flags=re.IGNORECASE)
        value = re.sub(r"\bzwembaden\b", "Fondsen", value, flags=re.IGNORECASE)
        value = re.sub(r"\bzwembad\b", "Fonds", value, flags=re.IGNORECASE)
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "protocol", value)
        value = value.replace("cosmolocal.krediet", "cosmolocal.credit")
        value = value.replace("Redeem”", "‘Inwisselen’")
        value = value.replace("Retire voucher”", "‘Waardebon buiten gebruik stellen’")
        value = value.replace("Credit limit”", "‘Kredietlimiet’")
        value = value.replace("Credit limits”", "‘Kredietlimieten’")
        value = re.sub(r"\bverplichtingenpool\b", "Commitmentfonds", value, flags=re.IGNORECASE)
        value = re.sub(r"\bcommitment pool\b", "Commitmentfonds", value, flags=re.IGNORECASE)
        value = re.sub(r"\bpoolbeheerder\b", "Fondsbeheerder", value, flags=re.IGNORECASE)
        if re.search(r"\bvouchers\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:vouchers?|coupons?)\b", "waardebonnen", value, flags=re.IGNORECASE)
        elif re.search(r"\bvoucher\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:voucher|coupon)\b", "waardebon", value, flags=re.IGNORECASE)
        if re.search(r"\bissuer\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:emittent|uitgevende instelling)\b", "uitgever", value, flags=re.IGNORECASE)
        if re.search(r"\bholder\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bdrager\b", "houder", value, flags=re.IGNORECASE)
        if re.search(r"\bfulfillment\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\bvervulling\b", "nakoming", value, flags=re.IGNORECASE)
        if re.search(r"\bdischarge\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\b(?:ontlading|lozing)\b", "afboeking", value, flags=re.IGNORECASE)
        if re.search(r"\bredemption\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\baflossing\b", "inwisseling", value, flags=re.IGNORECASE)
        if re.search(r"\boffering\b", source, flags=re.IGNORECASE):
            value = re.sub(r"\boffer(?:gave|ande)\b", "aanbod", value, flags=re.IGNORECASE)
        return value

    if locale == "hi":
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "प्रोटोकॉल", value)
        value = value.replace("Redeem”", "‘भुनाएँ’")
        value = value.replace("Retire voucher”", "‘वाउचर रिटायर करें’")
        value = value.replace("Credit limit”", "‘क्रेडिट सीमा’")
        value = value.replace("Credit limits”", "‘क्रेडिट सीमाएँ’")
        value = re.sub(r"स्विमिंग\s+पूल", "पूल", value)
        value = re.sub(r"तैराकी\s+का\s+तालाब", "पूल", value)
        value = re.sub(r"प्रतिबद्धता\s+समूह", "प्रतिबद्धता पूल", value)
        value = re.sub(r"पूल\s+स्टीवर्ड", "पूल प्रबंधक", value)
        if re.search(r"\bvoucher", source, flags=re.IGNORECASE):
            value = re.sub(r"वाउचर|कूपन", "वाउचर", value)
        if re.search(r"\bissuer\b", source, flags=re.IGNORECASE):
            value = re.sub(r"उत्सर्जक|निर्गमकर्ता", "जारीकर्ता", value)
        if re.search(r"\bholder\b", source, flags=re.IGNORECASE):
            value = re.sub(r"धारक", "धारक", value)
        if re.search(r"\bfulfillment\b", source, flags=re.IGNORECASE):
            value = re.sub(r"पूर्ति|परिपूर्ति", "वादे की पूर्ति", value)
        if re.search(r"\bdischarge\b", source, flags=re.IGNORECASE):
            value = re.sub(r"निर्वहन|मुक्ति", "दायित्व की समाप्ति", value)
        if re.search(r"\bredemption\b", source, flags=re.IGNORECASE):
            value = re.sub(r"मोचन", "भुनाने", value)
        return value

    if locale == "zh":
        value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "协议", value)
        value = value.replace("太空.信贷", "cosmolocal.credit")
        value = value.replace("太空局部.信贷", "cosmolocal.credit")
        value = value.replace("议定书", "协议")
        value = value.replace("承诺结合", "承诺汇聚")
        value = value.replace("承诺组合", "承诺汇聚")
        value = value.replace("游泳池", "资金池")
        value = value.replace("发行商", "发行方")
        value = value.replace("Redeem”", "“兑付”")
        value = value.replace("Retire voucher”", "“停用代金券”")
        value = value.replace("Credit limit”", "“信用额度”")
        value = value.replace("Credit limits”", "“信用额度”")
        if re.search(r"\bvouchers?\b", source, flags=re.IGNORECASE):
            value = re.sub(r"优惠(?:券|票|书|证)", "代金券", value)
        if re.search(r"\bcurrent\b", source, flags=re.IGNORECASE):
            value = value.replace("电流", "当前")
        if re.search(r"\bfulfillment\b", source, flags=re.IGNORECASE):
            value = value.replace("实现", "履约")
        if re.search(r"\bdischarge\b", source, flags=re.IGNORECASE):
            value = value.replace("排放", "核销")
            value = value.replace("放弃", "核销")
        if re.search(r"\bredemption\b", source, flags=re.IGNORECASE):
            value = value.replace("赎金表", "兑付出示")
            value = value.replace("赎回的介绍", "兑付出示")
            value = value.replace("赎回表达", "兑付出示")
            value = value.replace("回复", "兑付")
        return value

    if locale != "fr":
        return value

    def pool_term(match: re.Match[str]) -> str:
        term = "Bassins" if match.group(0).lower().endswith("s") else "Bassin"
        return term if match.group(0)[0].isupper() else term.lower()

    value = re.sub(r"\bpools?\b", pool_term, value, flags=re.IGNORECASE)
    value = re.sub(r"(?<!CLC )\bApp\b", "application", value)
    value = re.sub(r"\bProtocol\b(?! v1\.1\.0)", "protocole", value)

    if re.search(r"\bvouchers\b", source, flags=re.IGNORECASE):
        value = re.sub(
            r"\b(?:bons d'achat|bons|coupons)\b(?!\s+d['’]échange)",
            "bons d’échange",
            value,
            flags=re.IGNORECASE,
        )
    elif re.search(r"\bvoucher\b", source, flags=re.IGNORECASE):
        value = re.sub(
            r"\b(?:bon d'achat|bon|coupon)\b(?!\s+d['’]échange)",
            "bon d’échange",
            value,
            flags=re.IGNORECASE,
        )
    if re.search(r"\bhops?\b", source, flags=re.IGNORECASE):
        value = re.sub(
            r"\bsauts?\b",
            lambda match: "étapes" if match.group(0).lower().endswith("s") else "étape",
            value,
            flags=re.IGNORECASE,
        )
    if re.search(r"\brake\b", source, flags=re.IGNORECASE):
        value = re.sub(
            r"\b(?:râteau|rake)(?:\s+de)?\s+réseau\b",
            "prélèvement de réseau",
            value,
            flags=re.IGNORECASE,
        )
        value = re.sub(r"\b(?:râteau|rake)\b", "prélèvement", value, flags=re.IGNORECASE)
    value = re.sub(r"bons? d'échange", lambda match: match.group(0).replace("'", "’"), value)
    return value


def split_long(
    value: str,
    tokenizer: spm.SentencePieceProcessor,
    max_tokens: int = 380,
) -> list[str]:
    pieces = [piece for piece in re.split(r"(?<=[.!?。؟;])\s+", value) if piece]
    chunks: list[str] = []
    current = ""
    for piece in pieces:
        if len(tokenizer.encode(piece, out_type=str)) > max_tokens:
            words = piece.split()
            word_chunk = ""
            for word in words:
                candidate = f"{word_chunk} {word}".strip()
                if word_chunk and len(tokenizer.encode(candidate, out_type=str)) > max_tokens:
                    chunks.append(word_chunk)
                    word_chunk = word
                else:
                    word_chunk = candidate
            if word_chunk:
                if current:
                    chunks.append(current)
                    current = ""
                chunks.append(word_chunk)
            continue
        candidate = f"{current} {piece}".strip()
        if current and len(tokenizer.encode(candidate, out_type=str)) > max_tokens:
            chunks.append(current)
            current = piece
        else:
            current = candidate
    if current:
        chunks.append(current)
    return chunks


class MarkdownTemplate:
    def __init__(self, source: str, *, preserve_inline_context: bool = False) -> None:
        self.source = source
        self.preserve_inline_context = preserve_inline_context
        self.segments: list[str] = []
        self.template: str | None = None

    def marker(self, value: str) -> str:
        if not value.strip():
            return value
        whitespace = re.fullmatch(r"(\s*)(.*?)(\s*)", value, flags=re.DOTALL)
        if whitespace and (whitespace.group(1) or whitespace.group(3)):
            return (
                whitespace.group(1)
                + self.marker(whitespace.group(2))
                + whitespace.group(3)
            )
        if self.preserve_inline_context:
            marker = f"CLCTRANSLATE{len(self.segments):05d}"
            self.segments.append(value)
            return marker
        if "<br/>" in value:
            return "<br/>".join(self.marker(part) for part in value.split("<br/>"))
        if re.search(r"<a\s+[^>]*>.*?</a>", value):
            output: list[str] = []
            offset = 0
            for match in re.finditer(r"(<a\s+[^>]*>)(.*?)(</a>)", value):
                output.append(self.marker(value[offset : match.start()]))
                output.append(
                    f"{match.group(1)}{self.marker(match.group(2))}{match.group(3)}"
                )
                offset = match.end()
            output.append(self.marker(value[offset:]))
            return "".join(output)
        if re.search(r"!?\[[^\]]*\]\([^)]*\)", value):
            output: list[str] = []
            offset = 0
            for match in re.finditer(r"(!?)\[([^\]]*)\]\(([^)]*)\)", value):
                output.append(self.marker(value[offset : match.start()]))
                output.append(
                    f"{match.group(1)}[{self.marker(match.group(2))}]({match.group(3)})"
                )
                offset = match.end()
            output.append(self.marker(value[offset:]))
            return "".join(output)
        if re.search(r"\*\*.+?\*\*", value):
            output: list[str] = []
            offset = 0
            for match in re.finditer(r"\*\*(.+?)\*\*", value):
                output.append(self.marker(value[offset : match.start()]))
                output.append(f"**{self.marker(match.group(1))}**")
                offset = match.end()
            output.append(self.marker(value[offset:]))
            return "".join(output)
        bold = re.fullmatch(r"(\s*)\*\*(.+?)\*\*(\s*)", value)
        if bold:
            content = bold.group(2)
            number = re.match(r"^(\d+(?:\.\d+)*[.)]?\s+)(.+)$", content)
            prefix = number.group(1) if number else ""
            content = number.group(2) if number else content
            marker = f"CLCTRANSLATE{len(self.segments):05d}"
            self.segments.append(content)
            return f"{bold.group(1)}**{prefix}{marker}**{bold.group(3)}"
        bold_prefix = re.fullmatch(r"(\s*)\*\*(.+?)\*\*(.+)", value)
        if bold_prefix:
            label_source = bold_prefix.group(2)
            label_suffix = ":" if label_source.endswith(":") else ""
            label = self.marker(remove_suffix(label_source, ":")) + label_suffix
            remainder_source = bold_prefix.group(3)
            separator = re.match(r"\s*", remainder_source).group(0)  # type: ignore[union-attr]
            remainder = self.marker(remainder_source[len(separator) :])
            return f"{bold_prefix.group(1)}**{label}**{separator}{remainder}"
        number = re.match(r"^(\s*\d+(?:\.\d+)*[.)]?\s+)(.+)$", value)
        prefix = number.group(1) if number else ""
        value = number.group(2) if number else value
        marker = f"CLCTRANSLATE{len(self.segments):05d}"
        self.segments.append(value)
        return prefix + marker

    def build(self) -> str:
        if self.template is not None:
            return self.template
        lines = self.source.splitlines()
        output: list[str] = []
        in_code = False
        in_math = False
        in_chart = False
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("```"):
                in_code = not in_code
                output.append(line)
                continue
            if stripped == "$$":
                in_math = not in_math
                output.append(line)
                continue
            if in_code or in_math:
                output.append(line)
                continue
            if line.startswith("import ") or line.startswith("export "):
                output.append(line.replace("../../components/", "../../../components/"))
                continue
            if re.fullmatch(r"\s*<[A-Z][A-Za-z0-9]*", line):
                output.append(line)
                continue
            property_match = re.fullmatch(r'(\s*[A-Za-z][A-Za-z0-9]*=")([^"]+)("\s*)', line)
            if property_match:
                output.append(
                    f"{property_match.group(1)}{self.marker(property_match.group(2))}"
                    f"{property_match.group(3)}"
                )
                continue
            if "chart={`" in line:
                in_chart = True
                output.append(line)
                continue
            if in_chart:
                if "`}" in line:
                    in_chart = False
                    output.append(line)
                    continue
                line = re.sub(
                    r'(?<=\[\")(.+?)(?=\"\])',
                    lambda match: self.marker(match.group(0)),
                    line,
                )
                line = re.sub(
                    r"(?<=\|)([^|]+)(?=\|)",
                    lambda match: self.marker(match.group(0)),
                    line,
                )
                output.append(line)
                continue
            if re.fullmatch(r"\s*\|?(?:\s*:?-+:?\s*\|)+\s*", line):
                output.append(line)
                continue
            if stripped.startswith("|") and stripped.endswith("|"):
                cells = line.split("|")
                output.append("|".join(self.marker(cell) if cell.strip() else cell for cell in cells))
                continue
            if re.fullmatch(r"\s*(?:</?[A-Z][^>]*>|[A-Z][A-Za-z]+\s*=.*|/>)\s*", line):
                label_match = re.search(r'label="([^"]+)"', line)
                if label_match:
                    value = self.marker(label_match.group(1))
                    line = line[: label_match.start(1)] + value + line[label_match.end(1) :]
                output.append(line)
                continue
            prefix_match = re.match(
                r"^(\s*(?:(?:#{1,6}|>|[-+*]|\d+[.)])\s+|\[[ xX]\]\s+))",
                line,
            )
            if prefix_match:
                prefix = prefix_match.group(1)
                output.append(prefix + self.marker(line[len(prefix) :]))
            else:
                output.append(self.marker(line))
        self.template = "\n".join(output) + ("\n" if self.source.endswith("\n") else "")
        return self.template

    def render(self, translated: list[str]) -> str:
        value = self.build()
        for index, segment in enumerate(translated):
            value = value.replace(f"CLCTRANSLATE{index:05d}", segment)
        if "CLCTRANSLATE" in value:
            raise ValueError("Not every Markdown translation marker was resolved")
        return value


def translate_segments(
    translator: NllbTranslator | MadladTranslator | MarianPairTranslator | CachedTranslator,
    segments: list[str],
    locale: str,
    canonical_terms: dict[str, str],
    app_glossary: dict[str, dict[str, str]],
    *,
    protect_names: bool = True,
    forward_beam_size: int = 4,
    back_translate: bool = True,
) -> tuple[list[str], dict[str, object]]:
    protected_segments: list[tuple[list[str], list[Protected]]] = []
    flat_chunks: list[str] = []
    chunk_counts: list[int] = []
    for segment in segments:
        manual = MANUAL_TRANSLATIONS.get(locale, {}).get(segment)
        if manual is None and re.fullmatch(
            r"[A-Za-z][A-Za-z0-9]*(?:\s*[·|]\s*[A-Za-z][A-Za-z0-9]*)+",
            segment,
        ):
            manual = segment
        if manual is not None:
            protected_segments.append(([manual], []))
            chunk_counts.append(0)
            continue
        protected_value, protected = protect_text(
            segment,
            locale,
            canonical_terms,
            app_glossary,
            protect_names=protect_names,
        )
        visible_source = protected_value
        for item in protected:
            visible_source = re.sub(
                re.escape(item.token), "", visible_source, flags=re.IGNORECASE
            )
        visible_source = re.sub(r"<[^>]+>", "", visible_source)
        chunks = (
            split_long(
                protected_value,
                translator.tokenizer,
                max_tokens=80 if locale == "dz" else 380,
            )
            if re.search(r"[A-Za-z]", visible_source)
            else [protected_value]
        )
        protected_segments.append((chunks, protected))
        if re.search(r"[A-Za-z]", visible_source):
            flat_chunks.extend(chunks)
            chunk_counts.append(len(chunks))
        else:
            chunk_counts.append(0)

    translated_chunks = translator.translate_many(
        flat_chunks,
        "en",
        locale,
        beam_size=forward_beam_size,
    )
    translated: list[str | None] = []
    retry_plans: list[tuple[int, str, list[Protected], list[str], int, int]] = []
    retry_natural_parts: list[str] = []
    offset = 0
    for source_segment, (source_chunks, protected), count in strict_zip(
        segments, protected_segments, chunk_counts
    ):
        value = (
            " ".join(translated_chunks[offset : offset + count])
            if count
            else source_chunks[0]
        )
        try:
            translated.append(
                normalize_translation(
                    source_segment, restore_text(value, protected), locale
                )
            )
        except ValueError:
            # A smaller model can paraphrase away an opaque token. Translate only
            # the natural-language spans around those tokens, then reassemble the
            # unit so contract names and identifiers cannot be lost.
            retry_source = " ".join(source_chunks)
            retry_parts = re.split(r"(〔\d+〕)", retry_source)
            natural_parts = [
                part
                for part in retry_parts
                if not re.fullmatch(r"〔\d+〕", part)
                and re.search(r"[A-Za-z]", part)
            ]
            retry_start = len(retry_natural_parts)
            retry_natural_parts.extend(natural_parts)
            translated.append(None)
            retry_plans.append(
                (
                    len(translated) - 1,
                    source_segment,
                    protected,
                    retry_parts,
                    retry_start,
                    len(retry_natural_parts),
                )
            )
        offset += count

    # Retry all natural-language spans in one durable batch. This avoids one
    # model invocation per policy unit for scripts in which the translation
    # model frequently paraphrases opaque protected tokens away.
    retry_results = translator.translate_many(
        retry_natural_parts, "en", locale, beam_size=1
    )
    for (
        index,
        source_segment,
        protected,
        retry_parts,
        retry_start,
        retry_end,
    ) in retry_plans:
        retry_translated = iter(retry_results[retry_start:retry_end])
        retry_value = "".join(
            part
            if re.fullmatch(r"〔\d+〕", part)
            or not re.search(r"[A-Za-z]", part)
            else next(retry_translated)
            for part in retry_parts
        )
        try:
            translated[index] = normalize_translation(
                source_segment, restore_text(retry_value, protected), locale
            )
        except ValueError as error:
            raise ValueError(f"source={source_segment!r}; {error}") from error

    final_translated = [value for value in translated if value is not None]
    if len(final_translated) != len(segments):
        raise ValueError("Not every translated policy unit was reconstructed")

    # Verification is a separate full back-translation pass over every unit.
    back_chunks = translator.translate_many(final_translated, locale, "en", beam_size=1) if back_translate else [''] * len(final_translated)
    similarities = [
        SequenceMatcher(None, source.casefold(), back.casefold()).ratio()
        for source, back in strict_zip(segments, back_chunks)
    ]
    review = {
        "units": len(segments),
        "meanBackTranslationSimilarity": round(sum(similarities) / len(similarities), 4)
        if similarities
        else 1.0,
        "unitsBelow0_35": sum(score < 0.35 for score in similarities),
        "scores": similarities,
        "backTranslations": back_chunks,
    }
    return final_translated, review


def review_scores(scores: list[float]) -> dict[str, float | int]:
    return {
        "units": len(scores),
        "meanBackTranslationSimilarity": round(sum(scores) / len(scores), 4)
        if scores
        else 1.0,
        "unitsBelow0_35": sum(score < 0.35 for score in scores),
    }


def json_template(value: object, segments: list[str]) -> object:
    if isinstance(value, str):
        index = len(segments)
        segments.append(value)
        return {"__clcTranslationIndex": index}
    if isinstance(value, list):
        return [json_template(item, segments) for item in value]
    if isinstance(value, dict):
        return {key: json_template(item, segments) for key, item in value.items()}
    return value


def render_json_template(value: object, translated: list[str]) -> object:
    if isinstance(value, dict) and set(value) == {"__clcTranslationIndex"}:
        return translated[int(value["__clcTranslationIndex"])]
    if isinstance(value, list):
        return [render_json_template(item, translated) for item in value]
    if isinstance(value, dict):
        return {key: render_json_template(item, translated) for key, item in value.items()}
    return value


def translate_json(
    value: object,
    translate: Callable[[list[str]], tuple[list[str], dict[str, float | int]]],
) -> tuple[object, list[dict[str, float | int]]]:
    reviews: list[dict[str, float | int]] = []
    if isinstance(value, str):
        translated, review = translate([value])
        reviews.append(review)
        return translated[0], reviews
    if isinstance(value, list):
        output = []
        for item in value:
            translated, item_reviews = translate_json(item, translate)
            output.append(translated)
            reviews.extend(item_reviews)
        return output, reviews
    if isinstance(value, dict):
        output = {}
        for key, item in value.items():
            translated, item_reviews = translate_json(item, translate)
            output[key] = translated
            reviews.extend(item_reviews)
        return output, reviews
    return value, reviews


def localize_links(value: str, locale: str, routes: set[str]) -> str:
    def replace_target(match: re.Match[str]) -> str:
        wrapper, target = match.groups()
        path, suffix = re.match(r"([^?#]+)(.*)", target).groups()  # type: ignore[union-attr]
        if path not in routes:
            return match.group(0)
        return f"{wrapper}/{locale}{path}{suffix}"

    value = re.sub(r"((?:\]\(|href=[\"']))(/[^)\"']+)", replace_target, value)
    return value


def insert_notice(value: str, notice: str) -> str:
    lines = value.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("# "):
            lines[index + 1 : index + 1] = ["", notice]
            break
    return "\n".join(lines) + "\n"


def replace_policy_preamble(
    value: str,
    route: str,
    catalog: dict[str, object],
    source_publication_date: str,
    translation_publication_date: str,
) -> str:
    lines = value.splitlines()
    heading_index = next(
        (index for index, line in enumerate(lines) if line.startswith("# ")),
        None,
    )
    if heading_index is None:
        raise ValueError(f"{route}: translated policy is missing its page heading")

    content_index = heading_index + 1
    while content_index < len(lines):
        line = lines[content_index]
        if not line.strip() or line.startswith("> ") or re.match(r"^\*\*.*\*\*$", line):
            content_index += 1
            continue
        break
    if content_index >= len(lines):
        raise ValueError(f"{route}: translated policy is missing its body")

    notice = catalog["notice"]
    metadata = catalog["metadata"]
    separator = catalog.get("metadataSeparator", ": ")
    replacement = [
        (
            f"> **{notice['title']}** {notice['body']} "
            f"[{notice['englishSource']}]({route})"
        ),
        "",
        f"**{metadata['sourceVersion']}{separator}{POLICY_REGISTRY['source']['version']}**",
        "",
        f"**{metadata['englishPublicationDate']}{separator}{source_publication_date}**",
        "",
        f"**{metadata['translationPublicationDate']}{separator}{translation_publication_date}**",
    ]
    # Replace only the translated metadata block. The introductory paragraph
    # before the first H2 is substantive policy text and must be retained.
    lines[heading_index + 1 : content_index] = [""] + replacement + [""]
    return "\n".join(lines) + "\n"


def aggregate_reviews(reviews: list[dict[str, float | int]]) -> dict[str, float | int]:
    units = sum(int(review["units"]) for review in reviews)
    if not units:
        return {"units": 0, "meanBackTranslationSimilarity": 1.0, "unitsBelow0_35": 0}
    weighted = sum(
        float(review["meanBackTranslationSimilarity"]) * int(review["units"])
        for review in reviews
    )
    return {
        "units": units,
        "meanBackTranslationSimilarity": round(weighted / units, 4),
        "unitsBelow0_35": sum(int(review["unitsBelow0_35"]) for review in reviews),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=Path)
    parser.add_argument(
        "--model-family",
        choices=["auto", "nllb", "madlad"],
        default="auto",
        help="Model prompt/tokenizer convention; auto detects from tokenizer files.",
    )
    parser.add_argument("--forward-model", type=Path)
    parser.add_argument("--back-model", type=Path)
    parser.add_argument(
        "--output-pages",
        type=Path,
        default=PAGES,
        help="Page-tree destination. Use a temporary path to compare a draft safely.",
    )
    parser.add_argument("--locales", nargs="*", choices=LOCALES, default=LOCALES)
    parser.add_argument(
        "--routes",
        nargs="*",
        help="Optional exact English routes to translate instead of the full corpus.",
    )
    parser.add_argument(
        "--routing-translation-date",
        help="Publication date for a focused production-routing translation candidate.",
    )
    parser.add_argument("--threads", type=int, default=10)
    parser.add_argument("--cache", type=Path)
    parser.add_argument(
        "--cache-batch-size",
        type=int,
        default=128,
        help="Number of uncached units translated before each durable cache write.",
    )
    parser.add_argument(
        "--manifest", type=Path, default=I18N / "translation-manifest.json"
    )
    parser.add_argument(
        "--policy-draft",
        action="store_true",
        help="Prepare only the four final policy pages in an isolated review workspace.",
    )
    parser.add_argument(
        "--policy-workspace",
        type=Path,
        help="Temporary output directory for a policy translation candidate.",
    )
    parser.add_argument("--policy-app-commit")
    parser.add_argument("--policy-source-date", dest="policy_source_date")
    parser.add_argument("--policy-translation-date", dest="policy_translation_date")
    args = parser.parse_args()
    routing_update = bool(args.routes and ROUTING_ROUTES.intersection(args.routes))

    if args.policy_draft:
        if len(args.locales) != 1:
            parser.error("--policy-draft requires exactly one --locales value")
        if not args.policy_workspace:
            parser.error("--policy-draft requires --policy-workspace")
        if not args.policy_app_commit:
            parser.error("--policy-draft requires --policy-app-commit")
        if not args.policy_source_date:
            parser.error("--policy-draft requires --policy-source-date")
        if not args.policy_translation_date:
            parser.error("--policy-draft requires --policy-translation-date")
        if args.routes:
            parser.error("--policy-draft selects the policy routes automatically")
        locale = args.locales[0]
        args.routes = POLICY_ROUTES
        args.output_pages = args.policy_workspace / "pages"
        args.manifest = args.policy_workspace / f"translation-manifest.{locale}.json"
        if not args.model and not args.forward_model and not args.back_model:
            args.model = (
                Path.home()
                / ".cache/clc-translation-models/madlad400-3b-mt-ct2-int8"
            )
            args.model_family = "madlad"
        if not args.cache:
            args.cache = (
                Path.home()
                / f".cache/clc-translation-models/policy-{locale}-translations.json"
            )
        translation_date = args.policy_translation_date
    else:
        if routing_update:
            if len(args.locales) != 1:
                parser.error("focused routing updates require exactly one locale")
            translation_date = (
                args.routing_translation_date
                or ROUTING_ROLLOUT["source"]["publicationDate"]
            )
        else:
            translation_dates = {
                TRANSLATION_DATES.get(locale, "10 October 2026")
                for locale in args.locales
            }
            if len(translation_dates) != 1:
                parser.error("generate locales with different publication dates separately")
            translation_date = translation_dates.pop()

    if args.cache:
        args.cache.parent.mkdir(parents=True, exist_ok=True)
    if args.policy_workspace:
        args.policy_workspace.mkdir(parents=True, exist_ok=True)
    if args.policy_draft:
        for route, source_entry in POLICY_REGISTRY["source"]["routes"].items():
            actual = digest((PAGES / source_entry["source"]).read_text())
            if actual != source_entry["sha256"]:
                parser.error(
                    f"{route} changed after the policy source was recorded; "
                    "review and update policy-locales.json before translating"
                )
        if args.model and not args.model.exists():
            parser.error(f"translation model does not exist: {args.model}")

    if args.forward_model or args.back_model:
        if not args.forward_model or not args.back_model or len(args.locales) != 1:
            parser.error(
                "--forward-model and --back-model require exactly one --locales value"
            )
        translator: NllbTranslator | MadladTranslator | MarianPairTranslator | CachedTranslator = MarianPairTranslator(
            args.forward_model, args.back_model, args.locales[0], args.threads
        )
        translation_method = "dedicated Marian translation with protected technical tokens"
    elif args.model:
        model_family = args.model_family
        if model_family == "auto":
            model_family = "madlad" if (args.model / "spiece.model").exists() else "nllb"
        if model_family == "madlad":
            unsupported = set(args.locales) - set(MadladTranslator.LANGUAGE_TAGS)
            if unsupported:
                parser.error(
                    "MADLAD is not configured for: " + ", ".join(sorted(unsupported))
                )
            translator = MadladTranslator(args.model, args.threads)
            translation_method = (
                "semantic MADLAD-400 translation with protected technical tokens"
            )
        else:
            translator = NllbTranslator(args.model, args.threads)
            translation_method = (
                "semantic NLLB translation with protected technical tokens"
            )
    else:
        parser.error("provide --model or both --forward-model and --back-model")
    if args.cache:
        translator = CachedTranslator(
            translator, args.cache, batch_size=args.cache_batch_size
        )
    glossary_data = json.loads((I18N / "glossary.json").read_text())
    if glossary_data["sourceAppCommit"] != APP_BASELINE:
        raise ValueError("The glossary is not synchronized to the required clc-app commit")
    app_glossary = glossary_data["terms"]
    english_splash = json.loads((I18N / "messages/en.json").read_text())
    english_ui = json.loads((I18N / "ui/en.json").read_text())
    english_navigation = json.loads((I18N / "navigation/en.json").read_text())
    all_sources = english_sources()
    routes = {route_for(path) for path in all_sources}
    sources = all_sources
    if args.routes:
        requested_routes = set(args.routes)
        sources = [
            source for source in all_sources if route_for(source) in requested_routes
        ]
        missing_routes = requested_routes - {route_for(source) for source in sources}
        if missing_routes:
            parser.error(
                "unknown route(s): " + ", ".join(sorted(missing_routes))
            )
    if args.routes and args.manifest.exists():
        manifest = json.loads(args.manifest.read_text())
        manifest["sourceAppCommit"] = APP_BASELINE
    else:
        manifest: dict[str, object] = {
            "sourceAppCommit": APP_BASELINE,
            "translationPublicationDate": translation_date,
            "status": "first-draft-review",
            "reviewProcess": [
                translation_method,
                "clarity normalization with complete-line context and the clc-app glossary",
                "unit-by-unit automated back-translation and structural verification",
            ],
            "pages": {},
        }
    if args.policy_draft:
        manifest.update(
            {
                "sourceAppCommit": APP_BASELINE,
                "status": "policy-translation-candidate",
                "policyTranslationPublicationDate": args.policy_translation_date,
                "policySourceAppCommit": args.policy_app_commit,
                "policyReviewProcess": [
                    translation_method,
                    "plain-language clarity review required before promotion",
                    "independent back-translation with every low-confidence unit recorded",
                ],
            }
        )
        manifest.pop("translationPublicationDate", None)
        manifest.pop("reviewProcess", None)

    for locale in args.locales:
        canonical_source = ["Commitment Pool", "Commitment Pools", "Pool Steward", "Pool Stewards"]
        canonical_terms = {
            source: app_glossary[source][locale] for source in canonical_source
        }

        def translate(values: list[str]):
            return translate_segments(
                translator,
                values,
                locale,
                canonical_terms,
                app_glossary,
                protect_names=True,
                # Use a wider forward beam for the candidate; independent
                # back-translation remains greedy and cache-compatible.
                forward_beam_size=4,
            )

        splash_path = I18N / f"messages/{locale}.json"
        splash_generated = not splash_path.exists()
        if splash_generated:
            splash_segments: list[str] = []
            splash_template = json_template(english_splash, splash_segments)
            splash_translated, splash_review = translate(splash_segments)
            splash = render_json_template(splash_template, splash_translated)
        else:
            splash = json.loads(splash_path.read_text())
            splash_review = {
                "units": 0,
                "meanBackTranslationSimilarity": 1.0,
                "unitsBelow0_35": 0,
            }
        ui_path = I18N / f"ui/{locale}.json"
        navigation_path = I18N / f"navigation/{locale}.json"
        if ui_path.exists() and navigation_path.exists():
            # Existing short interface and navigation labels have already been
            # reviewed in context. Preserve them during page-only updates.
            ui = json.loads((I18N / f"ui/{locale}.json").read_text())
            navigation = json.loads((I18N / f"navigation/{locale}.json").read_text())
            ui_review = {"units": 0, "meanBackTranslationSimilarity": 1.0, "unitsBelow0_35": 0}
            nav_review = {"units": 0, "meanBackTranslationSimilarity": 1.0, "unitsBelow0_35": 0}
        else:
            ui_segments: list[str] = []
            ui_template = json_template(english_ui, ui_segments)
            ui_translated, ui_review = translate(ui_segments)
            ui = render_json_template(ui_template, ui_translated)
            # Reuse the app-aligned controls already reviewed for the splash page.
            ui["controls"] = {
                key: splash["controls"][key]
                for key in ["language", "colorTheme", "lightMode", "darkMode"]
            }
            nav_segments: list[str] = []
            nav_template = json_template(english_navigation, nav_segments)
            nav_translated, nav_review = translate(nav_segments)
            navigation = render_json_template(nav_template, nav_translated)
        if routing_update:
            routing_notice = (
                f"This is a translation of White Paper v{ROUTING_ROLLOUT['source']['whitePaperVersion']}. "
                f"The English source was published on {ROUTING_ROLLOUT['source']['publicationDate']}. "
                f"This translation was published on {translation_date}. "
                "English is the source text."
            )
            notice_translation, notice_review = translate([routing_notice])
            ui["whitePaper"]["translationNotice"] = notice_translation[0]
        else:
            notice_review = {
                "units": 0,
                "meanBackTranslationSimilarity": 1.0,
                "unitsBelow0_35": 0,
            }
        locale_reviews: list[dict[str, float | int]] = [
            splash_review,
            ui_review,
            nav_review,
            notice_review,
        ]
        page_jobs: list[tuple[Path, str, MarkdownTemplate, int, int]] = []
        all_page_segments: list[str] = []
        for source_path in sources:
            source = source_path.read_text()
            template = MarkdownTemplate(
                source,
                preserve_inline_context=args.policy_draft,
            )
            template.build()
            start = len(all_page_segments)
            all_page_segments.extend(template.segments)
            page_jobs.append(
                (source_path, source, template, start, len(all_page_segments))
            )

        policy_catalog_template = None
        policy_catalog_start = len(all_page_segments)
        if args.policy_draft:
            policy_catalog_segments: list[str] = []
            policy_catalog_template = json_template(
                POLICY_CATALOG_SOURCE,
                policy_catalog_segments,
            )
            all_page_segments.extend(policy_catalog_segments)
        policy_catalog_end = len(all_page_segments)

        try:
            all_translated, all_review = translate(all_page_segments)
        except ValueError as error:
            raise ValueError(f"documentation corpus: {error}") from error
        all_scores = all_review.pop("scores")
        all_back_translations = all_review.pop("backTranslations")

        policy_catalog = None
        if args.policy_draft and policy_catalog_template is not None:
            policy_catalog = render_json_template(
                policy_catalog_template,
                all_translated[policy_catalog_start:policy_catalog_end],
            )
            policy_catalog.update(
                {
                    "status": "translation-candidate",
                    "sourcePublicationDate": args.policy_source_date,
                    "translationPublicationDate": args.policy_translation_date,
                    "sourceAppCommit": args.policy_app_commit,
                    "metadataSeparator": ": ",
                }
            )

        rendered_pages: list[tuple[Path, str]] = []
        policy_page_reviews: dict[str, dict[str, float | int]] = {}
        low_confidence_units: list[dict[str, object]] = []
        for source_path, source, template, start, end in page_jobs:
            translated_segments = all_translated[start:end]
            review = review_scores(all_scores[start:end])
            translated = template.render(translated_segments)
            translated = re.sub(
                r"\*\*\s*([^*\n]*?\S)\s*\*\*",
                lambda match: f"**{match.group(1)}**",
                translated,
            )
            translated = localize_links(translated, locale, routes)
            route = route_for(source_path)

            if args.policy_draft:
                if policy_catalog is None:
                    raise ValueError("policy catalog was not generated")
                translated = replace_policy_preamble(
                    translated,
                    route,
                    policy_catalog,
                    args.policy_source_date,
                    args.policy_translation_date,
                )
                policy_page_reviews[route] = review
            if args.policy_draft or routing_update:
                for unit_index, (source_unit, translated_unit, back_translation, score) in enumerate(
                    strict_zip(
                        template.segments,
                        translated_segments,
                        all_back_translations[start:end],
                        all_scores[start:end],
                    )
                ):
                    if score < 0.35:
                        low_confidence_units.append(
                            {
                                "route": route,
                                "unit": unit_index,
                                "score": round(score, 4),
                                "source": source_unit,
                                "translation": translated_unit,
                                "backTranslation": back_translation,
                                "reviewed": False,
                            }
                        )

            if source_path == PAGES / "protocol/network.mdx":
                diagram_messages = ui["chrome"]
                translated = translated.replace(
                    "<MermaidDiagram\n",
                    "<MermaidDiagram\n"
                    f"  scrollMessage={json.dumps(diagram_messages['diagramScroll'], ensure_ascii=False)}\n"
                    f"  errorMessage={json.dumps(diagram_messages['diagramError'], ensure_ascii=False)}\n",
                )

            if route == "/governance/terms":
                legal = ui["legal"]
                notice = (
                    f"> **{legal['translationTitle']}.** {legal['translationNotice']} "
                    f'<a data-english-source="true" href="/governance/terms" hrefLang="en">'
                    f"{legal['englishSource']}</a>."
                )
                translated = insert_notice(translated, notice)
            elif route.startswith("/white-paper"):
                paper = ui["whitePaper"]
                notice = (
                    f"> **{paper['translationTitle']}.** {paper['translationNotice']} "
                    f'<a data-english-source="true" href="{route}" hrefLang="en">'
                    f"{paper['englishSource']}</a>."
                )
                translated = insert_notice(translated, notice)
                if route == "/white-paper" and routing_update:
                    translated = translated.replace(
                        "Cosmo-Local-Credit-CLC-White-Paper-v9.pdf",
                        f"Cosmo-Local-Credit-CLC-White-Paper-v9-{locale}.pdf",
                    )
                elif route == "/white-paper":
                    localized_pdf = (
                        ROOT
                        / "docs/public/white-paper"
                        / f"Cosmo-Local-Credit-CLC-White-Paper-v8-{locale}.pdf"
                    )
                    if localized_pdf.exists():
                        translated = translated.replace(
                            "Cosmo-Local-Credit-CLC-White-Paper-v8.pdf",
                            f"Cosmo-Local-Credit-CLC-White-Paper-v8-{locale}.pdf",
                        )
                if route == "/white-paper/archive":
                    if routing_update:
                        translated = translated.replace(
                            "Cosmo-Local-Credit-CLC-White-Paper-v8.pdf",
                            f"Cosmo-Local-Credit-CLC-White-Paper-v8-{locale}.pdf",
                        )
                    translated += f"\n> {paper['archivedEnglishOnly']}\n"

            relative = source_path.relative_to(PAGES)
            destination = args.output_pages / locale / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            rendered_pages.append((destination, translated))
            locale_reviews.append(review)

            pages = manifest["pages"]
            page_entry = pages.setdefault(  # type: ignore[union-attr]
                route,
                {
                    "source": relative.as_posix(),
                    "sourceSha256": digest(source),
                    "locales": {},
                },
            )
            page_entry["locales"][locale] = {  # type: ignore[index]
                "sha256": digest(translated),
                "review": review,
            }

        # Write only after the full locale has translated and verified successfully.
        if splash_generated and not args.policy_draft:
            splash_path.write_text(
                json.dumps(splash, ensure_ascii=False, indent=2) + "\n"
            )
        if not args.policy_draft:
            catalog_root = I18N if args.output_pages == PAGES else args.output_pages.parent / "i18n"
            (catalog_root / "ui").mkdir(parents=True, exist_ok=True)
            (catalog_root / "navigation").mkdir(parents=True, exist_ok=True)
            (catalog_root / f"ui/{locale}.json").write_text(
                json.dumps(ui, ensure_ascii=False, indent=2) + "\n"
            )
            (catalog_root / f"navigation/{locale}.json").write_text(
                json.dumps(navigation, ensure_ascii=False, indent=2) + "\n"
            )
        for destination, translated in rendered_pages:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(translated)

        if args.policy_draft:
            if policy_catalog is None:
                raise ValueError("policy catalog was not generated")
            summary = aggregate_reviews(list(policy_page_reviews.values()))
            manifest["policyBackTranslationReview"] = {
                **summary,
                "threshold": 0.35,
                "lowConfidenceReport": f"policy-review.{locale}.json",
            }
            (args.policy_workspace / f"policy-catalog.{locale}.json").write_text(
                json.dumps(policy_catalog, ensure_ascii=False, indent=2) + "\n"
            )
            (args.policy_workspace / f"policy-review.{locale}.json").write_text(
                json.dumps(
                    {
                        "locale": locale,
                        "sourceAppCommit": args.policy_app_commit,
                        "sourceHashes": {
                            route: POLICY_REGISTRY["source"]["routes"][route]["sha256"]
                            for route in POLICY_ROUTES
                        },
                        "summary": summary,
                        "pages": policy_page_reviews,
                        "mandatoryReview": [
                            "public and private field distinctions",
                            "exact recipient lookup",
                            "public-blockchain permanence",
                            "lawful bases, transfers, and retention",
                            "children and safeguarding",
                            "complaints and reporting instructions",
                            "complete natural-language page skim",
                        ],
                        "lowConfidenceUnits": low_confidence_units,
                    },
                    ensure_ascii=False,
                    indent=2,
                )
                + "\n"
            )
        elif routing_update:
            summary = aggregate_reviews(locale_reviews)
            manifest["routingSourceAppCommit"] = ROUTING_ROLLOUT["source"]["appCommit"]
            manifest["routingSourceCoreCommit"] = ROUTING_ROLLOUT["source"]["coreCommit"]
            manifest["routingSourceProtocolCommit"] = ROUTING_ROLLOUT["source"]["protocolCommit"]
            manifest["routingWhitePaperVersion"] = ROUTING_ROLLOUT["source"]["whitePaperVersion"]
            manifest["routingTranslationPublicationDate"] = translation_date
            manifest["routingBackTranslationReview"] = {
                **summary,
                "threshold": 0.35,
                "lowConfidenceReport": f"routing-review.{locale}.json",
            }
            review_path = args.output_pages.parent / f"routing-review.{locale}.json"
            review_path.write_text(
                json.dumps(
                    {
                        "locale": locale,
                        "sourceAppCommit": ROUTING_ROLLOUT["source"]["appCommit"],
                        "sourceCoreCommit": ROUTING_ROLLOUT["source"]["coreCommit"],
                        "sourceProtocolCommit": ROUTING_ROLLOUT["source"]["protocolCommit"],
                        "whitePaperVersion": ROUTING_ROLLOUT["source"]["whitePaperVersion"],
                        "translationPublicationDate": translation_date,
                        "summary": summary,
                        "mandatoryReview": [
                            "route discovery is estimated and the pinned-block quote is authoritative",
                            "current maximum route depth is three Pool swaps",
                            "same-chain Calibur batch uses revertOnFailure and per-hop bounds",
                            "Safes and other contract wallets are unsupported by the current route quote",
                            "Pool and protocol fees are per hop and there is no current route-service fee",
                            "Solidity SwapRouter remains quote-only",
                            "participant routing does not authorize Pool rebalancing",
                            "settlement remains separate from voucher fulfillment and discharge",
                            "complete natural-language page skim",
                        ],
                        "lowConfidenceUnits": low_confidence_units,
                    },
                    ensure_ascii=False,
                    indent=2,
                )
                + "\n"
            )

        print(f"{locale}: {aggregate_reviews(locale_reviews)}", flush=True)

    args.manifest.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()

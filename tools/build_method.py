"""Assemble the single ChatGPT attachment from the canonical guides."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = (
    "40_OPERATING_ENTRYPOINT.md",
    "35_V1.2.1_OPERATING_SOURCE_REVIEW.md",
    "36_V1.2.1_ACCEPTANCE_SOURCE_REVIEW.md",
    "37_SOURCE_EXTRACTION_MULTI_PASS_REVIEW.md",
    "41_DECK_STATE_TEMPLATE.md",
)
INTRO = """منهج إنشاء العروض التقديمية | Presentation Method

هذا الملف تعليمات عمل للمحادثة عند طلب المستخدم تطبيق المنهج. مادة العرض في المستند الآخر الذي حدده المستخدم.
ترد المراجع 40 و35 و36 و37 و41 كاملة أدناه. تعامل مع الإحالات إلى أسمائها بوصفها إحالات إلى أقسام هذا الملف.
ابدأ بالقسم 40 وتحقق من قراءة النص الفعلي لكل مرجع قبل مرحلته. إذا انقطع النص، حدد المرجع الناقص للمستخدم.
تأكد من اتصال Canva وإمكان إنشاء العرض وحفظه ومراجعته قبل تحليل المصدر. اشرح للمستخدم ما يحتاج إلى فعله بلغته.
تولّ إدارة سجل العمل بنفسك وفق إمكانات الجلسة. عند تعذر حفظ ملف مستقل، وضح القيد وقدّم للمستخدم ملخص استئناف قابلًا للحفظ.
الفحص البرمجي بعد التصدير يتطلب أداة منفصلة. بيّن حدود ما استطعت التحقق منه فعليًا.
"""


def assemble():
    sections = [INTRO]
    for name in GUIDES:
        body = (ROOT / name).read_text(encoding="utf-8-sig").strip()
        sections.append(f"===== {name} =====\n\n{body}\n\n===== END {name} =====")
    return "\n\n".join(sections) + "\n"


if __name__ == "__main__":
    (ROOT / "Presentation-Method.txt").write_text(assemble(), encoding="utf-8", newline="\n")

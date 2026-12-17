# الفحص التقني للمطورين | Technical guide

[العربية](README.md) · [English](README.en.md)

## فحص PowerPoint محليًا

هذه أداة اختيارية لفحص ملف مصدّر. نزّل المستودع وفك الضغط وافتح الطرفية في مجلده. تحتاج إلى Python 3.10 أو أحدث ومكتبته القياسية. شغّل الأوامر منفردة.

The optional checker reads editable shapes and table cells from a PPTX archive. Use Python 3.10+ from the repository root. Run each command separately.

```sh
python 32_PPTX_FONT_GATE_NATIVE_PT.py examples/font-check.pptx --minimum 18 --output pass.json
python 32_PPTX_FONT_GATE_NATIVE_PT.py examples/font-check.pptx --minimum 22 --output revise.json
```

[ملف الاختبار / Test fixture](examples/font-check.pptx) مخصّص لاختبار القياسات. يحتوي على ثلاث شرائح في كل منها عنوان بحجم 36 نقطة وسطر بحجم 20 نقطة. يختلف عن مثال المكتبة التعليمي ذي الشرائح الخمس.

| Report | Expected result | Exit |
|---|---|---|
| pass.json | PASS_FONT_METADATA · 6 elements at or above 18 pt | 0 |
| revise.json | REVISE · one 20 pt line on each of slides 1, 2 and 3 | 1 |

لفحص عرضك استبدل مسار الملف، مثلًا بعد حفظه باسم library.pptx في المجلد نفسه.

```sh
python 32_PPTX_FONT_GATE_NATIVE_PT.py library.pptx --minimum 18 --output library-report.json
```

راجع `failed_slide_numbers` و`slides`. تعني `UNVERIFIED` تعذّر قياس بعض العناصر، ورمزها 1 عند غياب مخالفات مؤكدة. تعني `BLOCKER` مشكلة في قراءة المدخل ورمزها 2. راجع رسائل الخطأ في الطرفية. تحتوي التقارير على نصوص الشرائح.

Read `failed_slide_numbers` and `slides`. Unresolved measurements without confirmed failures produce `UNVERIFIED` (exit 1). Input scan errors produce `BLOCKER` on stderr (exit 2). Keep reports private because they include slide text.

## التخطيط | Layout

تظهر في `layout_review` الفقرات العربية التي تحتاج مراجعة الاتجاه أو المحاذاة. يقدّر الفاحص احتمال التجاوز الرأسي بجمع أكبر قياس نص في كل فقرة ومقارنته بارتفاع المربع. راجع التنسيق الموروث والتوسيط المقصود والتفاف السطور والتحجيم التلقائي والنصوص داخل الصور والرسوم في PowerPoint.

Layout warnings are advisory. The checker looks for explicit RTL and right alignment in Arabic paragraphs. The overflow estimate sums the largest font size in each paragraph and compares it with the box height. Inspect wrapping, auto-fit, inherited styles, intentional centering, charts and images in PowerPoint. The exit status reflects font metadata.

## مراجع التشغيل | Maintainer references

- [40 · مدخل التشغيل / Entry point](40_OPERATING_ENTRYPOINT.md)
- [35 · إجراءات الإنتاج / Production](35_V1.2.1_OPERATING_SOURCE_REVIEW.md)
- [36 · مراجعة الجودة / Acceptance](36_V1.2.1_ACCEPTANCE_SOURCE_REVIEW.md)
- [37 · مراجعة المصدر / Source review](37_SOURCE_EXTRACTION_MULTI_PASS_REVIEW.md)
- [41 · سجل العرض / Deck state](41_DECK_STATE_TEMPLATE.md)
- [فهرس القراءة المجزأة / Segmented reading](reading/INDEX.md)
- [تعليمات الوكيل / Agent instructions](AGENTS.md)

بعد تحديث المراجع، حدّث الأجزاء المناظرة وأعد بناء ملف التعليمات قبل الاختبار. Regenerate the attachment after editing the guides, then run the tests.

```sh
python tools/build_method.py
python -m unittest discover -s tests
```

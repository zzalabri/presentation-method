# Presentation Method

[العربية](README.md) · [MIT license](LICENSE) · [Contributing](CONTRIBUTING.md)

Presentation Method helps authors turn Arabic research into slides and check the exported PowerPoint file. The Python checker reads editable text in shapes and tables directly from the PPTX archive. It runs offline with Python 3.10+ and the standard library.

## Try the checker

Download and extract the repository. From its root, run each command separately.

```sh
python 32_PPTX_FONT_GATE_NATIVE_PT.py examples/font-check.pptx --minimum 18 --output pass.json
python 32_PPTX_FONT_GATE_NATIVE_PT.py examples/font-check.pptx --minimum 22 --output revise.json
```

The [sample deck](examples/font-check.pptx) contains three 36 pt titles and three 20 pt lines. The first command returns 0 and PASS_FONT_METADATA. The second intentionally returns 1 and REVISE on slides 1, 2 and 3. Unresolved measurements return 1 with UNVERIFIED when there are no failures. Input errors return 2. Treat reports as private because they contain slide text.

Inspect each slide's layout_review for Arabic paragraphs without explicit right alignment or RTL direction and possible vertical overflow. The height estimate sums the largest measured font size per paragraph. Inherited styles, wrapping, auto-fit and intentional centering need visual review. Layout warnings are advisory. Check charts and images in PowerPoint.

## Try the research workflow

Attach the [fictional library memo](examples/library.docx) to a session with Canva access and provide the repository URL. Start with the [reading index](reading/INDEX.md). Ask for three Arabic slides covering the decision, evidence and recommendation. Review the sample before approval.

Visits rose from 800 to 1,000, a 25% increase. A reading week coincided with longer hours. The memo recommends counting evening visits separately for another month. Confirm that the slides preserve this uncertainty. Export from Canva, substitute your PPTX path in the first command, then inspect the file in PowerPoint and record the outcome using the [state template](41_DECK_STATE_TEMPLATE.md).

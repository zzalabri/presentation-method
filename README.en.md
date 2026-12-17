# Turn a report into a PowerPoint presentation with ChatGPT and Canva

[العربية](README.md) · [Try a worked example](examples/README.md#english) · [Troubleshooting](FAQ.md#english)

You have ten minutes to present a long report. Which findings deserve a slide? Attach your document and tell ChatGPT who will be listening and what decision they need to make. Presentation Method guides ChatGPT through selecting evidence, checking the numbers and designing slides in Canva.

**Review three slides before committing to a design.** Once you approve the sample, ChatGPT completes the deck and shares an editable Canva link. You download the PowerPoint file yourself.

## 1. Connect Canva to ChatGPT

You need a ChatGPT account with access to the Canva plugin, a Canva account that supports presentation creation and PowerPoint export, and a Word (.docx) or PDF document.

1. In ChatGPT, open **Settings → Plugins** and search for **Canva**.
2. Select **Install plugin** if shown, then **Connect**. Sign in to the Canva account where you want to save the deck. Review and authorize the requested permissions.
3. Start a new chat. Type `@Canva` and select Canva from the suggestions, or select it from the **+** menu. Check that Canva is available in this chat. [OpenAI connection guide](https://help.openai.com/en/articles/20001494-connecting-and-managing-app-accounts-in-chatgpt)

## 2. Attach two files and send this prompt

**[Download Presentation-Method.txt](Presentation-Method.txt?raw=true)**. If the text opens in your browser, save it as `Presentation-Method.txt` or use GitHub’s download button. Attach it alongside your report or the [fictional library memo in Arabic](examples/library.docx?raw=true). ChatGPT reads the Arabic instructions and can produce your slides in English.

The method file includes the [original operating prompt](35_V1.2.1_OPERATING_SOURCE_REVIEW.md), which guides ChatGPT through selecting content, designing slides and reviewing the deck. You can open the link to read the full instructions in Arabic.

**Copy only the activation prompt below** to ask ChatGPT to apply the method to your document. Add your audience, goal and speaking time if you know them.

```text
Use Presentation-Method.txt as your working instructions. Use only the other attachment for slide content.
First check that you can read both files and create, save and review a Canva presentation.
If anything is missing, tell me how to fix it. Ask for any missing presentation details in one message.
Prepare an English presentation for my audience. Check the numbers and conclusions against the source.
Create three actual sample slides in Canva so I can review the style and content. Pause for my approval.
After approval, complete and review the deck, then send the editable Canva link so I can export it to PowerPoint.
```

For the library example, add “I have three minutes to help the library committee decide whether to extend opening hours. Make five slides.”

## 3. Review the three slides

Open the preview. Can you read the text comfortably? Does each headline reflect the evidence? Check the figures against your report. Here are three replies you can use.

| Goal | Message to send |
|---|---|
| Adjust the design | Make the numbers bigger, shorten the text and show me the revised sample. |
| Correct a claim | Show that visits rose during the trial and explain why the cause is uncertain. |
| Finish the deck | I approve the sample. Complete the remaining slides in the same style, review the deck and send the Canva link. |

## 4. Export and review in PowerPoint

Open the Canva link. Check the slide count and order, then make any final edits.

**Share → Download → File type → Microsoft PowerPoint (.pptx)**

Select **All pages**, then **Download**. Open the file in PowerPoint and run the slide show. Check fonts, line endings, numbers and text direction. If something shifted, upload the file in the same chat and identify the slide and issue. Download the revised version from Canva after the correction.

---

[FAQ](FAQ.md#english) · [Technical guide](TECHNICAL.md) · [Contributing](CONTRIBUTING.md) · [Changes](CHANGELOG.md) · [MIT license](LICENSE)

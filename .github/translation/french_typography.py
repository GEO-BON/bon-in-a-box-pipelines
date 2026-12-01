"""OQLF typography fixes for translated prose.

Keep the rules in sync with ui/scripts/fix_french_typography.py in the
pipeline-engine repository.
"""

import re

NBSP = "\u00a0"
NNBSP = "\u202f"

PROTECTED = re.compile(
    r"{{[\s\S]*?}}"
    r"|`+[^`\n]*`+"
    r"|\\[^\n]"
    r"|<!--[\s\S]*?-->"
    r"|<[^>\n]*>"
    r"|(?<=\])\([^)\n]*\)"
    r"|(?<=\])\[[^]\n]*\]"
    r"|https?://[^\s<>]+"
    r"|[\w.+-]+@[\w.-]+\.[\w-]+"
    r"|&(?:#\d+|#x[\da-fA-F]+|[a-zA-Z]+);"
    r"|\b[\w-]+(?:\.[\w-]+)+\b"
)


def fix_prose(text):
    text = text.replace("...", "…").replace("'", "’")
    text = re.sub(r"[ \u00a0]+([?!;])", NNBSP + r"\1", text)
    text = re.sub(r":(?=[^\s\d])", ": ", text)
    text = re.sub(r"(?<!\u00a0)[ \u202f]*:(?=\s|$)", NBSP + ":", text)
    text = re.sub(r"[ \u00a0\u202f]+([,.])", r"\1", text)
    text = re.sub(r'([,.])(?=[^\s\d.,)\]"»”’])', r"\1 ", text)
    text = re.sub(r"«[ \u00a0\u202f]*", "«" + NBSP, text)
    text = re.sub(r"[ \u00a0\u202f]*»", NBSP + "»", text)
    text = re.sub(r"\( +", "(", text)
    text = re.sub(r" +\)", ")", text)
    text = re.sub(r"(\d)[ \u202f]*%", r"\1" + NBSP + "%", text)
    text = re.sub(r" +([—–])", NBSP + r"\1", text)
    return re.sub(r" {2,}", " ", text)


def fix_text(text):
    marker = "\ue000"
    while marker in text:
        marker += "\ue000"
    protected = []

    def mask(match):
        protected.append(match.group())
        return f"{marker}{len(protected) - 1}\ue001"

    text = fix_prose(PROTECTED.sub(mask, text))
    for index, value in enumerate(protected):
        text = text.replace(f"{marker}{index}\ue001", value)
    return text

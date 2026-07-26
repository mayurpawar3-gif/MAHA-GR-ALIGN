import re

from backend.intelligence.preprocess.base import BaseCleaner


class WhitespaceCleaner(BaseCleaner):

    def clean(self, document):

        for page in document.pages:

            text = page.text

            text = re.sub(r"[ \t]+", " ", text)

            text = re.sub(r"\n{3,}", "\n\n", text)

            page.text = text.strip()

        document.cleaning_steps.append(
            "Whitespace normalized"
        )

        return document
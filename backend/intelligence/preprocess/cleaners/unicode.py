import unicodedata

from backend.intelligence.preprocess.base import BaseCleaner


class UnicodeNormalizer(BaseCleaner):

    def clean(self, document):

        for page in document.pages:

            page.text = unicodedata.normalize(
                "NFC",
                page.text
            )

        document.cleaning_steps.append(
            "Unicode normalized"
        )

        return document
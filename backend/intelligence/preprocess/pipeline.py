from backend.intelligence.core.models import CleanDocument


class PreprocessingPipeline:

    def __init__(self):

        self.cleaners = []

    def add(self, cleaner):

        self.cleaners.append(cleaner)

    def run(self, document: CleanDocument):

        for cleaner in self.cleaners:

            document = cleaner.clean(document)

        return document
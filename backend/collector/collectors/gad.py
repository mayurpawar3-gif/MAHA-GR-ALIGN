from .base import BaseCollector


class GADCollector(BaseCollector):

    def run(self):

        print("=" * 60)
        print("General Administration Collector")
        print("=" * 60)

        self.browser.open(self.config["url"])

        print("Searching Sections...")

        # we'll implement this next
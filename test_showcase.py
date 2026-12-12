import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import TestCase

from showcase import EVENTS, HIGHLIGHTS, showcase


class ShowcaseTests(TestCase):
    def test_featured_hour_matches_summary(self):
        self.assertEqual(len(EVENTS), 24)
        self.assertEqual(EVENTS.index(max(EVENTS)), 13)
        self.assertEqual(EVENTS[15], 91)
        self.assertEqual(set(HIGHLIGHTS), {3, 15})

    def test_svg_files_are_current(self):
        assets = Path(__file__).with_name("assets")
        for small, filename in [(True, "sentinel-small.svg"), (False, "sentinel.svg")]:
            with self.subTest(filename=filename):
                svg = (assets / filename).read_text(encoding="utf-8")
                self.assertEqual(showcase(small), svg)
                root = ET.fromstring(svg)
                self.assertEqual(len(root.findall(".//*[@class='bar']")), 24)

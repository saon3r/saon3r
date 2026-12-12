import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import TestCase

from showcase import ATTEMPTS, SOURCES, showcase


class ShowcaseTests(TestCase):
    def test_featured_hours_match_summary(self):
        self.assertEqual(ATTEMPTS.index(max(ATTEMPTS)), 13)
        self.assertEqual(SOURCES.index(max(SOURCES)), 15)
        self.assertEqual((ATTEMPTS[13], ATTEMPTS[15]), (94, 91))
        self.assertEqual((SOURCES[13], SOURCES[15]), (21, 63))

    def test_svg_files_are_current(self):
        assets = Path(__file__).with_name("assets")
        for small, filename in [(True, "sentinel-small.svg"), (False, "sentinel.svg")]:
            with self.subTest(filename=filename):
                svg = (assets / filename).read_text(encoding="utf-8")
                self.assertEqual(showcase(small), svg)
                series = ET.fromstring(svg).findall(".//{*}polyline")
                self.assertEqual([len(s.attrib["points"].split()) for s in series], [24, 24])

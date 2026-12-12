from unittest import TestCase
from releases import START, END, update


def example(repo):
    return {"tag_name": "v1.0.0" if repo == "sentinel" else "v2.0.0",
            "published_at": "2026-01-02T00:00:00Z" if repo == "sentinel" else "2026-01-03T00:00:00Z"}


class RefreshTests(TestCase):
    source = f"before\n{START}\nold\n{END}\nafter"

    def test_only_the_release_list_changes(self):
        actual = update(self.source, example)
        self.assertTrue(actual.startswith("before\n" + START))
        self.assertTrue(actual.endswith(END + "\nafter"))
        self.assertLess(actual.index("AramHex"), actual.index("Sentinel"))
        self.assertEqual(update(actual, example), actual)

    def test_bad_markers(self):
        for text in ("missing", END + START, self.source + END):
            with self.assertRaises(ValueError):
                update(text, example)

    def test_reject_markup(self):
        with self.assertRaises(ValueError):
            update(self.source, lambda repo: dict(example(repo), tag_name="v2](bad)"))

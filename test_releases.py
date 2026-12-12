from unittest import TestCase
from releases import START, END, update


def example():
    return {"tag_name": "v1.0.0"}


class RefreshTests(TestCase):
    source = f"before\n{START}\nold\n{END}\nafter"

    def test_only_the_release_list_changes(self):
        actual = update(self.source, example)
        self.assertTrue(actual.startswith("before\n" + START))
        self.assertTrue(actual.endswith(END + "\nafter"))
        self.assertIn("https://github.com/saon3r/sentinel/releases/tag/v1.0.0", actual)
        self.assertEqual(actual.count("/releases/tag/"), 1)
        self.assertEqual(update(actual, example), actual)

    def test_bad_markers(self):
        for text in ("missing", END + START, self.source + END):
            with self.assertRaises(ValueError):
                update(text, example)

    def test_reject_markup(self):
        with self.assertRaises(ValueError):
            update(self.source, lambda: dict(example(), tag_name="v2](bad)"))

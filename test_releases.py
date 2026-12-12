from unittest import TestCase

from releases import END, PROJECTS, START, update


def stub_fetch(repo: str) -> str:
    return "v1.0.0"


class RefreshTests(TestCase):
    source = f"before\n{START}\nold\n{END}\nafter"

    def test_updates_all_featured_project_releases(self):
        actual = update(self.source, stub_fetch)
        self.assertTrue(actual.startswith("before\n" + START))
        self.assertTrue(actual.endswith(END + "\nafter"))
        for repo, _, _ in PROJECTS:
            self.assertIn(f"https://github.com/saon3r/{repo}/releases/tag/v1.0.0", actual)
        self.assertEqual(actual.count("/releases/tag/"), len(PROJECTS))
        self.assertEqual(update(actual, stub_fetch), actual)

    def test_bad_markers(self):
        for text in ("missing", END + START, self.source + END):
            with self.assertRaises(ValueError):
                update(text, stub_fetch)

    def test_reject_markup_injection_in_tag(self):
        with self.assertRaises(ValueError):
            update(self.source, lambda _repo: "v2](bad)")

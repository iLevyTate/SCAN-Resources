import unittest

from prepare_release import prepare


class ReleaseMetadataTests(unittest.TestCase):
    citation = 'cff-version: 1.2.0\n  version: 1.1.0\nversion: "2.1.1"\n'
    log = "## [Unreleased]\nLater\n## [2.1.1] - 2026-10-13\n### Changed\nFix\n## [2.1.0]\nOlder\n"

    def test_exact_section_and_bare_release_tag(self):
        for tag in (None, "v2.1.1", "2.1.1"):
            with self.subTest(tag=tag):
                self.assertEqual(prepare(self.citation, self.log, tag), ("2.1.1", "### Changed\nFix"))

    def test_tag_must_match_exactly(self):
        for tag in ("", "2.1.0", "2x1x1", "v2.1.1 ", "v2.1.1\nanother-line"):
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                prepare(self.citation, self.log, tag)

    def test_missing_or_ambiguous_metadata(self):
        for citation in ("  version: 2.1.1", self.citation * 2, "version: invalid"):
            with self.subTest(citation=citation), self.assertRaises(ValueError):
                prepare(citation, self.log)

    def test_notes_are_unique_nonempty_and_literal(self):
        for log in ("## [2.1.1]\n\n## [2.1.0]\nOlder", "## [2x1x1]\nWrong", self.log * 2):
            with self.subTest(log=log), self.assertRaises(ValueError):
                prepare(self.citation, log)

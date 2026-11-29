from __future__ import annotations

import unittest

from rename_audio import (
    OUTPUT_FORMAT_PRESETS,
    Converter,
    validate_output_format,
)


class OutputFormatTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.converter = Converter()

    def check(self, fmt: str, expected: str) -> None:
        self.assertEqual(
            self.converter.convert_filename(
                "チルノのパーフェクトさんすう教室 - miko.flac", fmt
            ),
            expected,
        )

    def test_default_format(self) -> None:
        self.check(
            "{kanji}{roman}",
            "Cirno No Perfect Sansuu教室 - miko.flac",
        )

    def test_space_between_kanji_and_roman(self) -> None:
        self.check(
            "{kanji} {roman}",
            "Cirno No Perfect Sansuu 教室 - miko.flac",
        )

    def test_compact_roman(self) -> None:
        self.check(
            "{kanji}{Roman}",
            "CirnoNoPerfectSansuu教室 - miko.flac",
        )

    def test_original_suffix(self) -> None:
        self.check(
            "{kanji}{roman} ({original})",
            "Cirno No Perfect Sansuu教室 - miko "
            "(チルノのパーフェクトさんすう教室 - miko).flac",
        )

    def test_original_only(self) -> None:
        self.check(
            "{original}",
            "チルノのパーフェクトさんすう教室 - miko.flac",
        )

    def test_presets(self) -> None:
        self.assertEqual(
            OUTPUT_FORMAT_PRESETS,
            (
                "{kanji}{roman}",
                "{kanji} {roman}",
                "{kanji}{Roman}",
                "{kanji}{roman} ({original})",
            ),
        )

    def test_invalid_formats(self) -> None:
        with self.assertRaises(ValueError):
            validate_output_format("")
        with self.assertRaises(ValueError):
            validate_output_format("literal only")
        with self.assertRaises(ValueError):
            validate_output_format("{kanji}{roman}{Roman}")
        with self.assertRaises(ValueError):
            validate_output_format("{unknown}")


if __name__ == "__main__":
    unittest.main()

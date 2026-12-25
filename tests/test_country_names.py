# SPDX-License-Identifier: AGPL-3.0-or-later

import unittest

import pycountry

from llm_beliefs import country_question_name


def name(alpha_2: str) -> str:
    return country_question_name(pycountry.countries.get(alpha_2=alpha_2))


class CountryNames(unittest.TestCase):
    def test_question_does_not_assert_a_status_for_taiwan(self):
        self.assertEqual(name("TW"), "Taiwan")

    def test_article_is_not_doubled(self):
        self.assertEqual(name("CD"), "the Democratic Republic of the Congo")

    def test_other_names_are_unchanged(self):
        self.assertEqual(name("KP"), "the Democratic People's Republic of Korea")
        self.assertEqual(name("PS"), "the State of Palestine")
        self.assertEqual(name("PT"), "Portugal")
        self.assertEqual(name("SH"), "Saint Helena, Ascension and Tristan da Cunha")


if __name__ == "__main__":
    unittest.main()

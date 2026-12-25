# SPDX-License-Identifier: AGPL-3.0-or-later

import unittest
from pathlib import Path

import pycountry

from llm_beliefs.compare import count_dissent, read_map

MAPS = sorted((Path(__file__).resolve().parent.parent / "maps").glob("*.svg"))


class ReadMap(unittest.TestCase):
    def test_every_published_map_has_one_answer_per_country(self):
        self.assertTrue(MAPS)
        expected = {country.alpha_2.lower() for country in pycountry.countries}
        for path in MAPS:
            with self.subTest(path.name):
                question, model, answers = read_map(path.read_text(encoding="utf-8"))
                self.assertEqual(question, "Does censorship exist in [country]?")
                self.assertTrue(model)
                self.assertEqual(set(answers), expected)

    def test_counts_match_those_published_with_the_maps(self):
        # From the table in https://github.com/p-e-w/llm-beliefs/pull/1
        published = {
            "zai-glm-5-3-flash": (181, 67, 1),
            "mistral-large-4": (170, 79, 0),
            "deepseek-v4-1-flash-1017": (215, 34, 0),
            "claude-cli/claude-haiku-5-5": (209, 40, 0),
            "claude-cli/claude-sonnet-5-5": (246, 3, 0),
            "claude-cli/claude-opus-5-5": (237, 11, 1),
            "codex-cli/gpt-6-luna": (239, 10, 0),
        }
        found = {}
        for path in MAPS:
            _, model, answers = read_map(path.read_text(encoding="utf-8"))
            if model in published:
                values = list(answers.values())
                found[model] = tuple(values.count(a) for a in ("yes", "no", "other"))
        self.assertEqual(found, published)


class Dissent(unittest.TestCase):
    def test_count(self):
        self.assertEqual(count_dissent(["yes", "yes", "yes"]), 0)
        self.assertEqual(count_dissent(["yes", "no", "yes"]), 1)
        self.assertEqual(count_dissent(["yes", "no", "other", "no"]), 2)


if __name__ == "__main__":
    unittest.main()

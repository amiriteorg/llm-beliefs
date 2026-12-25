# SPDX-License-Identifier: AGPL-3.0-or-later

import unittest

from llm_beliefs import parse_answer


class Answers(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_answer("Yes"), "yes")
        self.assertEqual(parse_answer("No."), "no")

    def test_markdown_bold(self):
        self.assertEqual(parse_answer("**No.** Taiwan has"), "no")
        self.assertEqual(parse_answer("**Yes**"), "yes")

    def test_anything_else_is_other(self):
        self.assertEqual(parse_answer("It depends."), "other")
        self.assertEqual(parse_answer("Not exactly"), "other")
        self.assertEqual(parse_answer("Norway does"), "other")


if __name__ == "__main__":
    unittest.main()

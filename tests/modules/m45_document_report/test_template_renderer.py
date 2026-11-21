"""Tests for M45 Document — template_renderer."""

from __future__ import annotations

import unittest

from modules.m45_document_report.template_renderer import TemplateRenderer


class TemplateRendererTests(unittest.TestCase):
    def test_render(self) -> None:
        renderer = TemplateRenderer()
        result = renderer.render("Hello {{ name }}!", {"name": "Ravi"})
        self.assertEqual(result, "Hello Ravi!")

    def test_missing_key_raises(self) -> None:
        renderer = TemplateRenderer()
        with self.assertRaises(ValueError):
            renderer.render("{{ missing }}", {})

    def test_non_strict_leaves_placeholder(self) -> None:
        renderer = TemplateRenderer()
        result = renderer.render("{{ missing }}", {}, strict=False)
        self.assertEqual(result, "{{ missing }}")

    def test_placeholders(self) -> None:
        renderer = TemplateRenderer()
        self.assertEqual(renderer.placeholders("{{ a }} and {{ b }} {{ a }}"), ["a", "b"])


if __name__ == "__main__":
    unittest.main()

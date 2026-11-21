"""Tests for M30 WhatsApp Operations — whatsapp_template."""

from __future__ import annotations

import unittest

from modules.m30_whatsapp.whatsapp_template import WhatsAppTemplate


class WhatsAppTemplateTests(unittest.TestCase):
    def test_render(self) -> None:
        template = WhatsAppTemplate("order_confirm", body="Hi {{name}}, your order {{order_id}} is confirmed.")
        self.assertEqual(
            template.render(name="Ravi", order_id="ORD-1"),
            "Hi Ravi, your order ORD-1 is confirmed.",
        )

    def test_placeholders(self) -> None:
        template = WhatsAppTemplate("t", body="Hi {{name}} and {{name}}")
        self.assertEqual(template.placeholders(), ["name"])

    def test_missing_variable_raises(self) -> None:
        template = WhatsAppTemplate("t", body="Hi {{name}}")
        with self.assertRaises(KeyError):
            template.render()


if __name__ == "__main__":
    unittest.main()

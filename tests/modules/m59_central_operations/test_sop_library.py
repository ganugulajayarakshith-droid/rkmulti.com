"""Tests for M59 Central Operations — sop_library."""

from __future__ import annotations

import unittest

from modules.m59_central_operations.sop import Sop
from modules.m59_central_operations.sop_library import SopLibrary


class SopLibraryTests(unittest.TestCase):
    def test_publish_and_get(self) -> None:
        library = SopLibrary()
        sop = Sop("SOP1", "Cash Handling", category="finance", content="body")
        library.publish(sop)
        self.assertEqual(library.get("SOP1"), sop)
        self.assertEqual(library.count(), 1)

    def test_duplicate_publish_raises(self) -> None:
        library = SopLibrary()
        library.publish(Sop("SOP1", "Cash Handling"))
        with self.assertRaises(ValueError):
            library.publish(Sop("SOP1", "Duplicate"))

    def test_document_for(self) -> None:
        library = SopLibrary()
        library.publish(Sop("SOP1", "Cash Handling", content="body", category="finance"))
        document = library.document_for("SOP1")
        self.assertEqual(document["title"], "Cash Handling")
        self.assertEqual(document["content"], "body")

    def test_unknown_document_raises(self) -> None:
        library = SopLibrary()
        with self.assertRaises(KeyError):
            library.document_for("NOPE")

    def test_by_category_and_status(self) -> None:
        library = SopLibrary()
        library.publish(Sop("SOP1", "A", category="finance", status="active"))
        library.publish(Sop("SOP2", "B", category="quality", status="draft"))
        self.assertEqual([s.sop_id for s in library.by_category("finance")], ["SOP1"])
        self.assertEqual([s.sop_id for s in library.by_status("draft")], ["SOP2"])


if __name__ == "__main__":
    unittest.main()

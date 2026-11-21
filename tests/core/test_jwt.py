"""Tests for M01 Core Kernel — JWT (Phase 4)."""

from __future__ import annotations

import unittest

from core.jwt import (
    JWTError,
    create_access_token,
    decode_access_token,
)


class JwtTests(unittest.TestCase):
    def test_roundtrip(self) -> None:
        token = create_access_token("usr_1", secret="s3cret", expires_in_seconds=3600)
        payload = decode_access_token(token, secret="s3cret")
        self.assertEqual(payload["sub"], "usr_1")
        self.assertIn("exp", payload)

    def test_extra_claims_preserved(self) -> None:
        token = create_access_token("usr_1", secret="s3cret", extra={"sid": "s1"})
        payload = decode_access_token(token, secret="s3cret")
        self.assertEqual(payload["sid"], "s1")

    def test_tampered_signature_rejected(self) -> None:
        token = create_access_token("usr_1", secret="s3cret")
        replacement = "A" if token[-1] != "A" else "B"
        bad = token[:-1] + replacement
        with self.assertRaises(JWTError) as ctx:
            decode_access_token(bad, secret="s3cret")
        self.assertEqual(ctx.exception.code, "JWT-0004")

    def test_wrong_secret_rejected(self) -> None:
        token = create_access_token("usr_1", secret="a")
        with self.assertRaises(JWTError):
            decode_access_token(token, secret="b")

    def test_expired_token_rejected(self) -> None:
        token = create_access_token("usr_1", secret="s3cret", expires_in_seconds=-1)
        with self.assertRaises(JWTError) as ctx:
            decode_access_token(token, secret="s3cret")
        self.assertEqual(ctx.exception.code, "JWT-0006")

    def test_malformed_token_rejected(self) -> None:
        with self.assertRaises(JWTError) as ctx:
            decode_access_token("not-a-valid-jwt", secret="s3cret")
        self.assertEqual(ctx.exception.code, "JWT-0003")

    def test_empty_secret_rejected(self) -> None:
        with self.assertRaises(JWTError) as ctx:
            create_access_token("usr_1", secret="")
        self.assertEqual(ctx.exception.code, "JWT-0002")


if __name__ == "__main__":
    unittest.main()

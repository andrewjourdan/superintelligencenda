"""Offline regression tests using synthetic data and response headers."""
from email.message import Message
import hashlib
import json
import unittest
from unittest.mock import patch

import audit_security_headers as audit
from verify_integrity import MARKER, matches, verify_bundle


class CheckTests(unittest.TestCase):
    def test_bundle(self):
        payload = "Synthetic NDA — test\n".encode()
        digest = hashlib.sha256(payload).hexdigest()
        packet = payload + MARKER + json.dumps({"document_sha256": digest}).encode()
        self.assertTrue(verify_bundle(packet))
        self.assertFalse(verify_bundle(b"!" + packet))
        self.assertFalse(verify_bundle(packet.replace(b"\n\n\n", b"\r\n\n\n")))
        self.assertTrue(matches(payload, digest.upper()))
        self.assertFalse(matches(packet, digest))
        for invalid in [payload, payload + MARKER + b"{}", payload + MARKER + b"invalid"]:
            with self.assertRaises(ValueError):
                verify_bundle(invalid)

    def test_headers(self):
        headers = Message()
        headers["strict-transport-security"] = "max-age=15552000; includeSubDomains"
        headers["x-content-type-options"] = "nosniff"
        headers["referrer-policy"] = "strict-origin-when-cross-origin"
        headers["content-security-policy"] = "default-src 'self'; frame-ancestors 'none'"
        self.assertEqual(list(audit.findings(headers)), [])
        headers.replace_header("strict-transport-security", "max-age=0")
        headers.replace_header("content-security-policy", "frame-ancestors *")
        self.assertEqual(len(list(audit.findings(headers))), 3)
        self.assertEqual(len(list(audit.findings(Message()))), 5)

    @patch("audit_security_headers.HTTPSConnection")
    def test_block_is_inconclusive(self, connection):
        conn = connection.return_value
        conn.getresponse.return_value.status = 403
        with patch("sys.stderr"):
            self.assertEqual(audit.main(), 2)
        conn.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()

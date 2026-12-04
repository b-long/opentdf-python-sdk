"""Tests that each new policy gets its own random UUID."""

import base64
import json
import unittest
import uuid
from unittest import mock

from otdf_python.config import KASInfo, TDFConfig
from otdf_python.nanotdf import NanoTDF
from otdf_python.tdf import TDF

from tests.mock_crypto import generate_rsa_keypair

NIL_UUID = "00000000-0000-0000-0000-000000000000"


def _assert_random_uuid(test: unittest.TestCase, value: str) -> None:
    parsed = uuid.UUID(value)
    test.assertNotEqual(value, NIL_UUID)
    test.assertEqual(parsed.version, 4)


class TestPolicyUUID(unittest.TestCase):
    """The KAS records the policy UUID in its audit log, so it must not be nil."""

    def test_tdf_policy_uuid_is_random(self):
        tdf = TDF()
        first = json.loads(tdf._build_policy_json(TDFConfig(attributes=[])))
        second = json.loads(tdf._build_policy_json(TDFConfig(attributes=[])))
        _assert_random_uuid(self, first["uuid"])
        _assert_random_uuid(self, second["uuid"])
        self.assertNotEqual(first["uuid"], second["uuid"])

    def test_tdf_manifest_policy_is_the_bound_policy(self):
        """The manifest must carry the same policy the key access was bound to."""
        kas_private_key, kas_public_key = generate_rsa_keypair()
        kas_info = KASInfo(
            url="https://kas.example.com", public_key=kas_public_key, kid="test-kid"
        )
        config = TDFConfig(kas_info_list=[kas_info], tdf_private_key=kas_private_key)
        tdf = TDF()
        bound = []
        wrap = tdf._wrap_key_for_kas

        def capture(key, kas_infos, policy_json):
            bound.append(policy_json)
            return wrap(key, kas_infos, policy_json)

        with mock.patch.object(tdf, "_wrap_key_for_kas", side_effect=capture):
            manifest, _size, _out = tdf.create_tdf(payload=b"hello", config=config)

        manifest_policy = base64.b64decode(
            manifest.encryptionInformation.policy
        ).decode()
        self.assertEqual(bound, [manifest_policy])
        _assert_random_uuid(self, json.loads(manifest_policy)["uuid"])

    def test_nanotdf_policy_uuid_is_random(self):
        nanotdf = NanoTDF()
        first = nanotdf._create_policy_object(["https://example.com/attr/a/value/b"])
        second = nanotdf._create_policy_object([])
        _assert_random_uuid(self, first.uuid)
        _assert_random_uuid(self, second.uuid)
        self.assertNotEqual(first.uuid, second.uuid)


if __name__ == "__main__":
    unittest.main()

"""Tests that each new policy gets its own random UUID."""

import json
import unittest
import uuid

from otdf_python.config import TDFConfig
from otdf_python.nanotdf import NanoTDF
from otdf_python.tdf import TDF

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

    def test_nanotdf_policy_uuid_is_random(self):
        nanotdf = NanoTDF()
        first = nanotdf._create_policy_object(["https://example.com/attr/a/value/b"])
        second = nanotdf._create_policy_object([])
        _assert_random_uuid(self, first.uuid)
        _assert_random_uuid(self, second.uuid)
        self.assertNotEqual(first.uuid, second.uuid)


if __name__ == "__main__":
    unittest.main()

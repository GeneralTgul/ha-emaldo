"""UID-base election (#68, #73)."""

from __future__ import annotations

from conftest import load

uid = load("uid_base")


def test_legacy_uid_needs_the_home_id_prefix():
    assert uid.has_legacy_uid("home1_battery_soc", "home1")
    assert not uid.has_legacy_uid("dev9_battery_soc", "home1")
    assert not uid.has_legacy_uid(None, "home1")
    assert not uid.has_legacy_uid(42, "home1")


def test_derive_uid_base_keeps_legacy_entries_on_home():
    assert uid.derive_uid_base(["home1_soc", "dev9_soc"], "home1") == uid.UID_BASE_HOME
    assert uid.derive_uid_base(["dev9_soc"], "home1") == uid.UID_BASE_DEVICE
    assert uid.derive_uid_base([], "home1") == uid.UID_BASE_DEVICE


def test_only_the_primary_slot_of_a_home_entry_is_legacy():
    assert uid.legacy_mode(uid.UID_BASE_HOME, is_primary=True)
    assert not uid.legacy_mode(uid.UID_BASE_HOME, is_primary=False)
    assert not uid.legacy_mode(uid.UID_BASE_DEVICE, is_primary=True)
    assert not uid.legacy_mode(None, is_primary=True)


def test_first_valid_device_skips_modules_without_an_id():
    devices = [{"id": ""}, {"id": "   "}, {}, {"id": 7}, {"id": "abc"}, {"id": "def"}]
    assert uid.first_valid_device(devices) == {"id": "abc"}
    assert uid.first_valid_device([{"id": ""}]) is None

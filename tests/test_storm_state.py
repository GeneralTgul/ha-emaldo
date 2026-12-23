"""Evidence gate for forcing fresh credentials after a stall (plan 2.1)."""

from __future__ import annotations

import pytest

from conftest import load

storm = load("storm_state")


@pytest.mark.parametrize(
    ("diag", "expected"),
    [
        (None, False),
        ({}, False),
        ({"last_reconnect_reason": "decrypt_gate_no_frame"}, True),
        ({"last_reconnect_reason": "force_logout by relay"}, True),
        ({"last_reconnect_reason": "21204"}, False),
        ({"drain_packets": 0, "drain_unparsed": 0}, False),
        ({"drain_packets": 1, "drain_unparsed": 1}, True),
        ({"drain_packets": 5, "drain_unparsed": 4}, True),
        ({"drain_packets": 5, "drain_unparsed": 3}, False),
    ],
)
def test_stall_reset_needs_fresh_creds(diag, expected):
    assert storm.stall_reset_needs_fresh_creds(diag) is expected

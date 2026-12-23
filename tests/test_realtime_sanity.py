"""Second-stage sanity check on realtime power readings."""

from __future__ import annotations

from conftest import load

rs = load("realtime_sanity")


def test_normal_readings_pass():
    data = {"battery_w": -1200, "solar_w": 3400.5, "grid_w": 0, "ev_w": None}
    assert rs.get_invalid_realtime_power_channels(data) == []


def test_out_of_range_and_non_numeric_channels_are_reported():
    data = {"battery_w": 600_000, "solar_w": "n/a", "grid_w": -500_001}
    assert rs.get_invalid_realtime_power_channels(data) == ["battery_w", "solar_w", "grid_w"]


def test_the_limit_itself_is_allowed():
    assert rs.get_invalid_realtime_power_channels({"grid_w": rs.REALTIME_POWER_ABS_MAX_W}) == []


def test_aux_channels_never_block_the_payload():
    assert rs.get_invalid_realtime_power_channels({"ip2_w": 10**9, "op2_w": "x"}) == []

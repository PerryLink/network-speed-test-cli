"""tests/test_utils.py - utils 模块单元测试"""
import pytest
from network_speed_test_cli.utils import (
    format_speed,
    format_ping,
    speed_to_angle,
)


class TestFormatSpeed:
    def test_zero(self):
        assert format_speed(0) == "0.00 Mbps"

    def test_typical_download(self):
        # 100 Mbps = 100_000_000 bits/s
        assert format_speed(100_000_000) == "100.00 Mbps"

    def test_small_value(self):
        assert format_speed(1_500_000) == "1.50 Mbps"


class TestFormatPing:
    def test_typical_ping(self):
        assert format_ping(15.5) == "15.50 ms"

    def test_zero(self):
        assert format_ping(0) == "0.00 ms"


class TestSpeedToAngle:
    def test_zero_speed(self):
        assert speed_to_angle(0) == 0

    def test_max_speed(self):
        assert speed_to_angle(200) == 180

    def test_half_speed(self):
        assert speed_to_angle(100) == 90

    def test_over_max_clamps_to_180(self):
        assert speed_to_angle(999) == 180

    def test_negative_clamps_to_0(self):
        assert speed_to_angle(-10) == 0

    def test_custom_max(self):
        assert speed_to_angle(50, max_speed=100) == 90

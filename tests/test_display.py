"""tests/test_display.py - display 模块单元测试"""
import pytest
from unittest.mock import patch, MagicMock
from network_speed_test_cli.display import _render_gauge, show_result
from rich.panel import Panel


class TestRenderGauge:
    def test_returns_panel(self):
        panel = _render_gauge(0, "测试")
        assert isinstance(panel, Panel)

    def test_low_speed_red(self):
        panel = _render_gauge(10, "下载速度", max_speed=200)
        # border_style should be red for low speed
        assert panel.border_style == "red"

    def test_high_speed_green(self):
        panel = _render_gauge(180, "下载速度", max_speed=200)
        assert panel.border_style == "green"

    def test_medium_speed_yellow(self):
        panel = _render_gauge(100, "下载速度", max_speed=200)
        assert panel.border_style == "yellow"


class TestShowResult:
    def test_shows_all_metrics(self, capsys):
        """show_result 能接受完整数据字典而不抛出异常"""
        data = {
            "ping": 15.2,
            "download": 85_000_000.0,
            "upload": 42_000_000.0,
            "server": "Shanghai",
        }
        # 不抛出异常即通过
        show_result(data)

    def test_shows_partial_metrics(self):
        """show_result 能处理只包含 ping 的字典"""
        data = {"ping": 20.0, "server": "Test"}
        show_result(data)  # 不抛出异常

    def test_empty_data(self):
        """show_result 能处理空字典"""
        show_result({})  # 不抛出异常

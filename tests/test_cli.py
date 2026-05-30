"""tests/test_cli.py - cli 模块单元测试"""
import pytest
from unittest.mock import patch, MagicMock


class TestRunMenu:
    @patch("network_speed_test_cli.cli.Prompt.ask", return_value="5")
    def test_exits_on_choice_5(self, mock_ask):
        """选择 5 时菜单正常退出"""
        from network_speed_test_cli.cli import run_menu
        run_menu()  # 不应抛出异常
        mock_ask.assert_called_once()

    @patch("network_speed_test_cli.cli._run_full_test")
    @patch("network_speed_test_cli.cli.Prompt.ask", side_effect=["1", "5"])
    def test_choice_1_calls_full_test(self, mock_ask, mock_full):
        """选择 1 时调用 _run_full_test"""
        from network_speed_test_cli.cli import run_menu
        run_menu()
        mock_full.assert_called_once()

    @patch("network_speed_test_cli.cli._run_ping_test")
    @patch("network_speed_test_cli.cli.Prompt.ask", side_effect=["2", "5"])
    def test_choice_2_calls_ping_test(self, mock_ask, mock_ping):
        """选择 2 时调用 _run_ping_test"""
        from network_speed_test_cli.cli import run_menu
        run_menu()
        mock_ping.assert_called_once()

    @patch("network_speed_test_cli.cli._run_download_test")
    @patch("network_speed_test_cli.cli.Prompt.ask", side_effect=["3", "5"])
    def test_choice_3_calls_download_test(self, mock_ask, mock_dl):
        """选择 3 时调用 _run_download_test"""
        from network_speed_test_cli.cli import run_menu
        run_menu()
        mock_dl.assert_called_once()

    @patch("network_speed_test_cli.cli._run_upload_test")
    @patch("network_speed_test_cli.cli.Prompt.ask", side_effect=["4", "5"])
    def test_choice_4_calls_upload_test(self, mock_ask, mock_ul):
        """选择 4 时调用 _run_upload_test"""
        from network_speed_test_cli.cli import run_menu
        run_menu()
        mock_ul.assert_called_once()

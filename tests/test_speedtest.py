"""tests/test_speedtest.py - speedtest 模块单元测试（使用 mock）"""
import pytest
from unittest.mock import MagicMock, patch


class TestTestPing:
    @patch("network_speed_test_cli.speedtest._get_client")
    def test_returns_ping_and_server(self, mock_get_client):
        mock_client = MagicMock()
        mock_client.results.ping = 15.2
        mock_client.results.server = {"name": "Shanghai Server"}
        mock_get_client.return_value = mock_client

        from network_speed_test_cli.speedtest import test_ping
        result = test_ping()

        assert result["ping"] == 15.2
        assert result["server"] == "Shanghai Server"

    @patch("network_speed_test_cli.speedtest._get_client")
    def test_unknown_server_fallback(self, mock_get_client):
        mock_client = MagicMock()
        mock_client.results.ping = 20.0
        mock_client.results.server = {}
        mock_get_client.return_value = mock_client

        from network_speed_test_cli.speedtest import test_ping
        result = test_ping()

        assert result["server"] == "Unknown"


class TestTestDownload:
    @patch("network_speed_test_cli.speedtest._get_client")
    def test_returns_download_speed(self, mock_get_client):
        mock_client = MagicMock()
        mock_client.download.return_value = 100_000_000.0
        mock_client.results.server = {"name": "Test Server"}
        mock_get_client.return_value = mock_client

        from network_speed_test_cli.speedtest import test_download
        result = test_download()

        assert result["download"] == 100_000_000.0
        mock_client.download.assert_called_once()


class TestTestAll:
    @patch("network_speed_test_cli.speedtest._get_client")
    def test_returns_all_metrics(self, mock_get_client):
        mock_client = MagicMock()
        mock_client.download.return_value = 85_000_000.0
        mock_client.upload.return_value = 42_000_000.0
        mock_client.results.ping = 15.2
        mock_client.results.server = {"name": "Beijing Server"}
        mock_get_client.return_value = mock_client

        from network_speed_test_cli.speedtest import test_all
        result = test_all()

        assert result["ping"] == 15.2
        assert result["download"] == 85_000_000.0
        assert result["upload"] == 42_000_000.0
        assert result["server"] == "Beijing Server"

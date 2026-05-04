"""speedtest.py - 封装 speedtest-cli 库的核心测速逻辑"""
import speedtest as _st

from .utils import show_error


def _get_client() -> _st.Speedtest:
    """初始化 speedtest 客户端并选择最佳服务器"""
    try:
        client = _st.Speedtest()
        client.get_best_server()
        return client
    except _st.ConfigRetrievalError:
        show_error("无法连接到测速服务器，请检查您的网络连接。")
        raise SystemExit(1)
    except Exception as exc:
        show_error(f"初始化测速客户端失败：{exc}")
        raise SystemExit(1)


def test_ping() -> dict:
    """测试网络延迟

    Returns:
        {"ping": float (ms), "server": str}
    """
    client = _get_client()
    ping = client.results.ping
    server = client.results.server.get("name", "Unknown")
    return {"ping": ping, "server": server}


def test_download() -> dict:
    """测试下载速度

    Returns:
        {"download": float (bits/s), "server": str}
    """
    client = _get_client()
    download = client.download()
    server = client.results.server.get("name", "Unknown")
    return {"download": download, "server": server}


def test_upload() -> dict:
    """测试上传速度

    Returns:
        {"upload": float (bits/s), "server": str}
    """
    client = _get_client()
    upload = client.upload()
    server = client.results.server.get("name", "Unknown")
    return {"upload": upload, "server": server}


def test_all() -> dict:
    """完整测速（Ping + 下载 + 上传）

    Returns:
        {
            "ping": float (ms),
            "download": float (bits/s),
            "upload": float (bits/s),
            "server": str
        }
    """
    client = _get_client()
    download = client.download()
    upload = client.upload()
    results = client.results
    return {
        "ping": results.ping,
        "download": download,
        "upload": upload,
        "server": results.server.get("name", "Unknown"),
    }

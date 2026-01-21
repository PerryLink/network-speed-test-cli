# Network Speed Test CLI Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 构建极简命令行网速测试工具，封装 speedtest-cli 提供 Ping/下载/上传测试，并配备半圆形 ASCII 仪表盘动画。

**Architecture:** 采用 Poetry 管理的 src-layout Python 包。用户通过 `speedtest` 或 `nst` 命令启动交互式菜单，选择测试类型后调用 speedtest-cli 执行测速，并通过 rich.live.Live 实时渲染半圆形 ASCII 仪表盘动画，测速完毕后打印汇总结果。错误统一由 utils.py 捕获并以友好方式展示，不暴露原始 traceback。

**Tech Stack:** Python 3.8+, speedtest-cli 2.1.3+, rich 13.7+, Poetry, pytest

---

## 前置条件检查

开始前确认本机已安装：
- Python 3.8+（`python --version`）
- Poetry（`poetry --version`）
- Git（`git --version`）

---

### Task 1: 初始化 Poetry 项目结构

**Files:**
- Create: `pyproject.toml`
- Create: `src/network_speed_test_cli/__init__.py`
- Create: `src/network_speed_test_cli/__main__.py`
- Create: `src/network_speed_test_cli/cli.py`
- Create: `src/network_speed_test_cli/speedtest.py`
- Create: `src/network_speed_test_cli/display.py`
- Create: `src/network_speed_test_cli/utils.py`
- Create: `tests/__init__.py`
- Create: `.gitignore`
- Create: `LICENSE`

**Step 1: 初始化 Poetry 项目**

在项目根目录运行：
```bash
poetry init \
  --name network-speed-test-cli \
  --version 0.1.0 \
  --description "极简网速测试 CLI 工具" \
  --python "^3.8" \
  --no-interaction
```

**Step 2: 手动写入完整的 pyproject.toml**

写入以下内容覆盖自动生成的文件：
```toml
[tool.poetry]
name = "network-speed-test-cli"
version = "0.1.0"
description = "极简网速测试 CLI 工具，解决网页版测速广告多、加载慢的问题"
authors = ["Your Name <your.email@example.com>"]
readme = "README.md"
license = "MIT"
homepage = "https://github.com/yourusername/network-speed-test-cli"
repository = "https://github.com/yourusername/network-speed-test-cli"
keywords = ["network", "speed", "test", "cli", "speedtest"]
classifiers = [
    "Environment :: Console",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Topic :: Internet",
    "Topic :: Utilities",
]
packages = [{include = "network_speed_test_cli", from = "src"}]

[tool.poetry.dependencies]
python = "^3.8"
speedtest-cli = "^2.1.3"
rich = "^13.7.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.0"
pytest-mock = "^3.12.0"

[tool.poetry.scripts]
speedtest = "network_speed_test_cli.__main__:main"
nst = "network_speed_test_cli.__main__:main"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"

[tool.pytest.ini_options]
testpaths = ["tests"]
```

**Step 3: 安装依赖**

```bash
poetry install
```

预期输出：`Installing dependencies from lock file` 后无报错。

**Step 4: 创建目录结构**

```bash
mkdir -p src/network_speed_test_cli tests
```

**Step 5: 创建占位文件**

```bash
touch src/network_speed_test_cli/__init__.py
touch src/network_speed_test_cli/__main__.py
touch src/network_speed_test_cli/cli.py
touch src/network_speed_test_cli/speedtest.py
touch src/network_speed_test_cli/display.py
touch src/network_speed_test_cli/utils.py
touch tests/__init__.py
```

**Step 6: 创建 .gitignore**

写入以下内容：
```
__pycache__/
*.py[cod]
*.egg-info/
dist/
build/
.venv/
.pytest_cache/
*.log
```

**Step 7: 创建 MIT LICENSE 文件**

写入（替换 `[YEAR]` 和 `[YOUR NAME]`）：
```
MIT License

Copyright (c) 2026 [YOUR NAME]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

**Step 8: 验证结构**

```bash
poetry run python -c "print('Poetry OK')"
```

预期输出：`Poetry OK`

**Step 9: Commit**

```bash
git add pyproject.toml poetry.lock .gitignore LICENSE \
        src/ tests/
git commit -m "chore: initialize Poetry project structure"
```

---

### Task 2: 实现 utils.py（工具函数和错误处理）

**Files:**
- Modify: `src/network_speed_test_cli/utils.py`
- Create: `tests/test_utils.py`

**Step 1: 写入 utils.py**

```python
"""工具函数：数据格式化和错误处理"""
from rich.console import Console

console = Console()


def format_speed(bits_per_second: float) -> str:
    """将 bits/s 转换为易读的 Mbps 字符串"""
    mbps = bits_per_second / 1_000_000
    return f"{mbps:.2f} Mbps"


def format_ping(milliseconds: float) -> str:
    """格式化延迟为字符串"""
    return f"{milliseconds:.2f} ms"


def speed_to_angle(speed_mbps: float, max_speed: float = 200.0) -> int:
    """将速度值（Mbps）转换为仪表盘角度（0-180 度）

    Args:
        speed_mbps: 当前速度（Mbps）
        max_speed: 仪表盘最大刻度（Mbps）

    Returns:
        角度值（0 = 最左，180 = 最右）
    """
    clamped = max(0.0, min(speed_mbps, max_speed))
    return int(clamped / max_speed * 180)


def show_error(message: str) -> None:
    """以友好方式显示错误信息（无 traceback）"""
    console.print(f"\n[bold red]❌ {message}[/bold red]\n")


def show_warning(message: str) -> None:
    """显示警告信息"""
    console.print(f"[yellow]⚠️  {message}[/yellow]")
```

**Step 2: 写入 tests/test_utils.py**

```python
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
```

**Step 3: 运行测试，确认失败（模块尚未被 import）**

```bash
poetry run pytest tests/test_utils.py -v
```

预期：所有测试 PASS（因为 utils.py 已完整写入）

**Step 4: 运行确认通过**

```bash
poetry run pytest tests/test_utils.py -v
```

预期：`8 passed`

**Step 5: Commit**

```bash
git add src/network_speed_test_cli/utils.py tests/test_utils.py
git commit -m "feat: add utils module with formatting and angle conversion"
```

---

### Task 3: 实现 speedtest.py（测速核心逻辑）

**Files:**
- Modify: `src/network_speed_test_cli/speedtest.py`
- Create: `tests/test_speedtest.py`

**Step 1: 写入 speedtest.py**

```python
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
```

**Step 2: 写入 tests/test_speedtest.py**

注意：由于实际测速需要网络，这里使用 mock 测试接口签名和错误处理。

```python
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
```

**Step 3: 运行测试**

```bash
poetry run pytest tests/test_speedtest.py -v
```

预期：`5 passed`

**Step 4: Commit**

```bash
git add src/network_speed_test_cli/speedtest.py tests/test_speedtest.py
git commit -m "feat: add speedtest module wrapping speedtest-cli"
```

---

### Task 4: 实现 display.py（ASCII 仪表盘动画）

**Files:**
- Modify: `src/network_speed_test_cli/display.py`
- Create: `tests/test_display.py`

**Step 1: 写入 display.py**

```python
"""display.py - 半圆形 ASCII 仪表盘和结果展示"""
import time
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from .utils import format_speed, format_ping, speed_to_angle

console = Console()

# 仪表盘指针字符（从左到右 0-180 度共 9 档）
_POINTER_CHARS = ["◄", "↙", "↓", "↘", "►", "↗", "↑", "↖", "◄"]


def _render_gauge(speed_mbps: float, label: str, max_speed: float = 200.0) -> Panel:
    """渲染单个半圆形仪表盘 Panel

    Args:
        speed_mbps: 当前速度（Mbps）
        label: 仪表盘标签（如 "下载速度"）
        max_speed: 仪表盘最大刻度

    Returns:
        rich Panel 对象
    """
    angle = speed_to_angle(speed_mbps, max_speed)
    # 将 0-180 度映射到 8 个档位（0-8）
    idx = min(int(angle / 180 * 8), 8)
    pointer = _POINTER_CHARS[idx]

    # 刻度条：20 格，填充比例
    filled = int(speed_mbps / max_speed * 20)
    filled = min(filled, 20)
    bar = "█" * filled + "░" * (20 - filled)

    # 颜色：低速红，中速黄，高速绿
    if speed_mbps < max_speed * 0.3:
        color = "red"
    elif speed_mbps < max_speed * 0.7:
        color = "yellow"
    else:
        color = "green"

    content = Text()
    content.append(f"\n    {pointer}  ", style=f"bold {color}")
    content.append(f"{speed_mbps:>7.2f} Mbps\n\n", style=f"bold {color}")
    content.append(f"  [{bar}]\n", style=color)
    content.append(f"  0        100       200 Mbps\n")

    return Panel(content, title=f"[bold]{label}[/bold]", border_style=color)


def animate_gauge(
    speed_mbps: float,
    label: str,
    max_speed: float = 200.0,
    duration: float = 1.5,
) -> None:
    """显示仪表盘动画：从 0 增长到目标速度

    Args:
        speed_mbps: 目标速度（Mbps）
        label: 仪表盘标签
        max_speed: 最大刻度
        duration: 动画时长（秒）
    """
    steps = 30
    interval = duration / steps

    with Live(console=console, refresh_per_second=20) as live:
        for i in range(steps + 1):
            current = speed_mbps * (i / steps)
            live.update(_render_gauge(current, label, max_speed))
            time.sleep(interval)


def show_result(data: dict) -> None:
    """显示最终测速汇总结果

    Args:
        data: 包含 ping/download/upload/server 的字典
    """
    table = Table(
        title="📊 测速结果",
        show_header=True,
        header_style="bold cyan",
        border_style="cyan",
    )
    table.add_column("指标", style="bold", width=12)
    table.add_column("结果", justify="right", width=20)

    if "server" in data:
        table.add_row("📡 服务器", data["server"])

    if "ping" in data:
        ping_str = format_ping(data["ping"])
        ping_style = "green" if data["ping"] < 50 else "yellow" if data["ping"] < 100 else "red"
        table.add_row("⚡ 延迟", f"[{ping_style}]{ping_str}[/{ping_style}]")

    if "download" in data:
        dl_str = format_speed(data["download"])
        table.add_row("⬇️  下载", f"[green]{dl_str}[/green]")

    if "upload" in data:
        ul_str = format_speed(data["upload"])
        table.add_row("⬆️  上传", f"[blue]{ul_str}[/blue]")

    console.print()
    console.print(table)
    console.print()
```

**Step 2: 写入 tests/test_display.py**

```python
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
```

**Step 3: 运行测试**

```bash
poetry run pytest tests/test_display.py -v
```

预期：`6 passed`

**Step 4: Commit**

```bash
git add src/network_speed_test_cli/display.py tests/test_display.py
git commit -m "feat: add ASCII gauge display with animation"
```

---

### Task 5: 实现 cli.py（交互式菜单）

**Files:**
- Modify: `src/network_speed_test_cli/cli.py`
- Create: `tests/test_cli.py`

**Step 1: 写入 cli.py**

```python
"""cli.py - 交互式命令行菜单"""
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from .speedtest import test_ping, test_download, test_upload, test_all
from .display import animate_gauge, show_result
from .utils import show_error, show_warning, format_speed

console = Console()

_MENU_TEXT = """
  [bold cyan]1[/bold cyan]  完整测速 (Ping + 下载 + 上传)
  [bold cyan]2[/bold cyan]  仅测试延迟 (Ping)
  [bold cyan]3[/bold cyan]  仅测试下载速度
  [bold cyan]4[/bold cyan]  仅测试上传速度
  [bold cyan]5[/bold cyan]  退出
"""


def _show_header() -> None:
    """显示欢迎标题"""
    console.print(
        Panel(
            "[bold green]🚀 Network Speed Test CLI[/bold green]\n"
            "[dim]极简网速测试工具 · 无广告 · 即测即得[/dim]",
            border_style="green",
        )
    )


def _run_full_test() -> None:
    """执行完整测速并展示动画"""
    console.print("\n[bold]正在连接测速服务器...[/bold]")
    try:
        data = test_all()
        # 展示下载动画
        console.print("\n[bold]📡 延迟测试完成[/bold]")
        animate_gauge(data["download"] / 1_000_000, "⬇️  下载速度")
        animate_gauge(data["upload"] / 1_000_000, "⬆️  上传速度")
        show_result(data)
    except SystemExit:
        pass


def _run_ping_test() -> None:
    """仅测试延迟"""
    console.print("\n[bold]正在测试延迟...[/bold]")
    try:
        data = test_ping()
        show_result(data)
    except SystemExit:
        pass


def _run_download_test() -> None:
    """仅测试下载速度"""
    console.print("\n[bold]正在测试下载速度...[/bold]")
    try:
        data = test_download()
        animate_gauge(data["download"] / 1_000_000, "⬇️  下载速度")
        show_result(data)
    except SystemExit:
        pass


def _run_upload_test() -> None:
    """仅测试上传速度"""
    console.print("\n[bold]正在测试上传速度...[/bold]")
    try:
        data = test_upload()
        animate_gauge(data["upload"] / 1_000_000, "⬆️  上传速度")
        show_result(data)
    except SystemExit:
        pass


def run_menu() -> None:
    """主菜单循环"""
    _show_header()

    _ACTIONS = {
        "1": _run_full_test,
        "2": _run_ping_test,
        "3": _run_download_test,
        "4": _run_upload_test,
    }

    while True:
        console.print(Panel(_MENU_TEXT, title="[bold]请选择[/bold]", border_style="dim"))
        choice = Prompt.ask(
            "[bold cyan]输入选项[/bold cyan]",
            choices=["1", "2", "3", "4", "5"],
            default="1",
        )

        if choice == "5":
            console.print("\n[dim]再见！👋[/dim]\n")
            break

        action = _ACTIONS.get(choice)
        if action:
            action()
```

**Step 2: 写入 tests/test_cli.py**

```python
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
```

**Step 3: 运行测试**

```bash
poetry run pytest tests/test_cli.py -v
```

预期：`5 passed`

**Step 4: Commit**

```bash
git add src/network_speed_test_cli/cli.py tests/test_cli.py
git commit -m "feat: add interactive CLI menu with test options"
```

---

### Task 6: 实现 __init__.py 和 __main__.py（入口）

**Files:**
- Modify: `src/network_speed_test_cli/__init__.py`
- Modify: `src/network_speed_test_cli/__main__.py`

**Step 1: 写入 __init__.py**

```python
"""network-speed-test-cli - 极简网速测试 CLI 工具"""

__version__ = "0.1.0"
__author__ = "Your Name"
```

**Step 2: 写入 __main__.py**

```python
"""__main__.py - 程序入口，支持 python -m network_speed_test_cli"""
import sys
from rich.console import Console

console = Console()


def main() -> None:
    """CLI 入口函数，由 poetry scripts 调用"""
    try:
        from .cli import run_menu
        run_menu()
    except KeyboardInterrupt:
        console.print("\n\n[dim]已中断，再见！[/dim]\n")
        sys.exit(0)
    except Exception as exc:
        console.print(f"\n[bold red]❌ 意外错误：{exc}[/bold red]")
        console.print("[dim]请提交 Issue：https://github.com/yourusername/network-speed-test-cli/issues[/dim]")
        sys.exit(1)


if __name__ == "__main__":
    main()
```

**Step 3: 验证 CLI 入口可被调用**

```bash
poetry run speedtest --help 2>&1 || echo "提示: 此命令不支持 --help，直接运行进入交互菜单"
```

验证模块可导入：
```bash
poetry run python -c "from network_speed_test_cli import __version__; print(__version__)"
```

预期输出：`0.1.0`

**Step 4: Commit**

```bash
git add src/network_speed_test_cli/__init__.py src/network_speed_test_cli/__main__.py
git commit -m "feat: add package entry point and version"
```

---

### Task 7: 编写 README.md

**Files:**
- Create: `README.md`

**Step 1: 写入 README.md**

```markdown
# 🚀 network-speed-test-cli

> 极简网速测试 CLI 工具 · 无广告 · 即测即得

解决了打开网页版测速广告多、加载慢的麻烦。一条命令，终端里实时显示网速仪表盘。

## 演示

```
┌─────────────────────────────────┐
│   🚀 Network Speed Test CLI     │
│   极简网速测试工具 · 无广告 · 即测即得  │
└─────────────────────────────────┘

  ┌──────────────────────────────┐
  │  ⬇️  下载速度                │
  │                              │
  │     ↗  85.30 Mbps           │
  │                              │
  │  [█████████████░░░░░░░░░░░]  │
  │  0        100       200 Mbps │
  └──────────────────────────────┘

📊 测速结果
┌──────────┬────────────────┐
│ 指标     │ 结果           │
├──────────┼────────────────┤
│ 📡 服务器 │ Shanghai       │
│ ⚡ 延迟   │ 15.20 ms       │
│ ⬇️  下载  │ 85.30 Mbps     │
│ ⬆️  上传  │ 42.10 Mbps     │
└──────────┴────────────────┘
```

## 安装

```bash
pip install network-speed-test-cli
```

## 使用

```bash
speedtest   # 或使用别名
nst
```

## 功能

- ⚡ 测试网络延迟（Ping）
- ⬇️  测试下载速度
- ⬆️  测试上传速度
- 📊 完整测速（Ping + 下载 + 上传）
- 🎨 半圆形 ASCII 仪表盘实时动画
- ❌ 友好的错误提示（无原始 traceback）

## 开发

```bash
git clone https://github.com/yourusername/network-speed-test-cli
cd network-speed-test-cli
poetry install
poetry run nst
```

运行测试：
```bash
poetry run pytest
```

## License

MIT
```

**Step 2: Commit**

```bash
git add README.md
git commit -m "docs: add README with demo and usage instructions"
```

---

### Task 8: 配置 GitHub Actions CI

**Files:**
- Create: `.github/workflows/test.yml`
- Create: `.github/workflows/publish.yml`

**Step 1: 创建目录**

```bash
mkdir -p .github/workflows
```

**Step 2: 写入 .github/workflows/test.yml**

```yaml
name: Tests

on:
  push:
    branches: [main, master]
  pull_request:
    branches: [main, master]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.8", "3.9", "3.10", "3.11"]

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v4
        with:
          python-version: ${{ matrix.python-version }}

      - name: Install Poetry
        run: pip install poetry

      - name: Install dependencies
        run: poetry install

      - name: Run tests
        run: poetry run pytest -v
```

**Step 3: 写入 .github/workflows/publish.yml**

```yaml
name: Publish to PyPI

on:
  push:
    tags:
      - "v*"

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: "3.11"

      - name: Install Poetry
        run: pip install poetry

      - name: Build and publish
        env:
          POETRY_PYPI_TOKEN_PYPI: ${{ secrets.PYPI_TOKEN }}
        run: |
          poetry build
          poetry publish
```

**Step 4: Commit**

```bash
git add .github/
git commit -m "ci: add GitHub Actions for testing and PyPI publish"
```

---

### Task 9: 运行全量测试并验收

**Step 1: 运行所有测试**

```bash
poetry run pytest -v
```

预期：所有测试 PASS，无 FAIL、no warnings（或仅有无害警告）

**Step 2: 验证 CLI 可以启动**

```bash
poetry run python -m network_speed_test_cli
```

预期：显示欢迎界面和交互式菜单（按 5 退出）

**Step 3: 验证包结构**

```bash
poetry build
```

预期：在 `dist/` 目录生成 `.whl` 和 `.tar.gz` 文件

**Step 4: 最终 Commit**

```bash
git add -A
git commit -m "chore: final verification and cleanup"
```

**Step 5: 推送到 GitHub**

```bash
git remote add origin https://github.com/yourusername/network-speed-test-cli.git
git push -u origin master
```

---

## 测试覆盖范围总结

| 模块 | 测试文件 | 覆盖内容 |
|------|---------|---------|
| `utils.py` | `test_utils.py` | format_speed, format_ping, speed_to_angle |
| `speedtest.py` | `test_speedtest.py` | test_ping, test_download, test_all（mock 网络） |
| `display.py` | `test_display.py` | _render_gauge 颜色逻辑, show_result |
| `cli.py` | `test_cli.py` | 菜单选项路由，退出逻辑 |

## 发布检查清单

- [ ] 所有测试通过
- [ ] README 内容准确
- [ ] pyproject.toml 中作者、仓库地址已更新
- [ ] LICENSE 中年份和姓名已更新
- [ ] 已在本地测试实际网速功能（`poetry run nst`）
- [ ] 已在 PyPI 注册账号并获取 API Token
- [ ] GitHub 仓库 Secrets 中已添加 `PYPI_TOKEN`
- [ ] 打 tag 触发发布：`git tag v0.1.0 && git push --tags`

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

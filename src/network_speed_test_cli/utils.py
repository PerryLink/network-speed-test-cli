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

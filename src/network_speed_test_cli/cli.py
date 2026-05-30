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

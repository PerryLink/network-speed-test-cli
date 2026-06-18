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

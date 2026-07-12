# network-speed-test-cli

[![PyPI version](https://img.shields.io/pypi/v/network-speed-test-cli.svg)](https://pypi.org/project/network-speed-test-cli/)
[![Python](https://img.shields.io/pypi/pyversions/network-speed-test-cli.svg)](https://pypi.org/project/network-speed-test-cli/)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Tests](https://github.com/PerryLink/network-speed-test-cli/actions/workflows/test.yml/badge.svg)](https://github.com/PerryLink/network-speed-test-cli/actions/workflows/test.yml)

**A minimal, ad-free network speed test tool for the terminal.**

Tired of browser-based speed tests with slow loading and ads? One command gives you a real-time speed dashboard right in your terminal.

---

## Features

- ⚡ Ping / latency test
- ⬇️ Download speed test
- ⬆️ Upload speed test
- 📊 Full test (Ping + Download + Upload)
- 🎨 Real-time ASCII gauge animation (semicircle style)
- ❌ Clean error messages — no raw tracebacks

## Quick Start

**Install via pip:**

```bash
pip install network-speed-test-cli
```

**Run:**

```bash
speedtest   # or use the alias
nst
```

## Usage

```text
┌─────────────────────────────────┐
│   Network Speed Test CLI        │
└─────────────────────────────────┘

  ┌──────────────────────────────────────┐
  │  ⬇️  Download Speed                  │
  │                                      │
  │     ↗    85.30 Mbps                 │
  │                                      │
  │  [█████████████░░░░░░░░░░░]          │
  │  0        100       200 Mbps         │
  └──────────────────────────────────────┘

📊 Results
┌──────────────┬─────────────────────┐
│ Metric       │ Result              │
├──────────────┼─────────────────────┤
│ 📡 Server    │ Shanghai            │
│ ⚡ Ping      │ 15.20 ms            │
│ ⬇️  Download  │ 85.30 Mbps          │
│ ⬆️  Upload    │ 42.10 Mbps          │
└──────────────┴─────────────────────┘
```

After launching, select a test option from the interactive menu:

| Option | Description |
|--------|-------------|
| 1      | Full test (all three) |
| 2      | Ping test only |
| 3      | Download test only |
| 4      | Upload test only |
| 5      | Exit |

## Project Structure

```
network-speed-test-cli/
├── src/
│   └── network_speed_test_cli/
│       ├── __init__.py      # Package version
│       ├── __main__.py      # Entry point
│       ├── cli.py           # Interactive CLI menu
│       ├── display.py       # ASCII gauge & result table
│       ├── speedtest.py     # Speed test logic
│       └── utils.py         # Shared helpers
├── tests/                   # pytest test suite
├── .github/workflows/       # CI/CD (test + PyPI publish)
├── pyproject.toml
└── README.md
```

## Tech Stack

| Component  | Technology |
|------------|-----------|
| Language   | Python 3.8+ |
| CLI UI     | [Rich](https://github.com/Textualize/rich) |
| Speed Test | [speedtest-cli](https://github.com/sivel/speedtest-cli) |
| Packaging  | [Poetry](https://python-poetry.org/) |
| Testing    | pytest |
| CI/CD      | GitHub Actions |

## License

Copyright 2026 PerryLink (novelnexusai@outlook.com)

Licensed under the [Apache License 2.0](LICENSE).

---

# network-speed-test-cli（中文）

[![PyPI version](https://img.shields.io/pypi/v/network-speed-test-cli.svg)](https://pypi.org/project/network-speed-test-cli/)
[![Python](https://img.shields.io/pypi/pyversions/network-speed-test-cli.svg)](https://pypi.org/project/network-speed-test-cli/)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Tests](https://github.com/PerryLink/network-speed-test-cli/actions/workflows/test.yml/badge.svg)](https://github.com/PerryLink/network-speed-test-cli/actions/workflows/test.yml)

**极简网速测试 CLI 工具 · 无广告 · 即测即得**

解决了打开网页版测速广告多、加载慢的麻烦。一条命令，终端里实时显示网速仪表盘。

---

## 核心特性

- ⚡ 测试网络延迟（Ping）
- ⬇️ 测试下载速度
- ⬆️ 测试上传速度
- 📊 完整测速（Ping + 下载 + 上传）
- 🎨 半圆形 ASCII 仪表盘实时动画
- ❌ 友好的错误提示（无原始 traceback）

## 快速开始

**安装：**

```bash
pip install network-speed-test-cli
```

**运行：**

```bash
speedtest   # 或使用别名
nst
```

## 使用指南

启动后，从交互式菜单中选择测试项目：

| 选项 | 说明 |
|------|------|
| 1    | 完整测速（三项全测） |
| 2    | 仅测延迟 |
| 3    | 仅测下载 |
| 4    | 仅测上传 |
| 5    | 退出 |

## 项目结构

```
network-speed-test-cli/
├── src/
│   └── network_speed_test_cli/
│       ├── __init__.py      # 包版本号
│       ├── __main__.py      # 入口
│       ├── cli.py           # 交互式 CLI 菜单
│       ├── display.py       # ASCII 仪表盘与结果表格
│       ├── speedtest.py     # 测速逻辑
│       └── utils.py         # 工具函数
├── tests/                   # pytest 测试套件
├── .github/workflows/       # CI/CD（测试 + PyPI 发布）
├── pyproject.toml
└── README.md
```

## 技术栈

| 组件    | 技术 |
|---------|------|
| 语言    | Python 3.8+ |
| CLI 界面 | [Rich](https://github.com/Textualize/rich) |
| 测速    | [speedtest-cli](https://github.com/sivel/speedtest-cli) |
| 打包    | [Poetry](https://python-poetry.org/) |
| 测试    | pytest |
| CI/CD   | GitHub Actions |

## 许可证

Copyright 2026 PerryLink (novelnexusai@outlook.com)

本项目采用 [Apache License 2.0](LICENSE) 协议开源。

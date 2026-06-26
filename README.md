# 🚀 network-speed-test-cli

> 极简网速测试 CLI 工具 · 无广告 · 即测即得

解决了打开网页版测速广告多、加载慢的麻烦。一条命令，终端里实时显示网速仪表盘。

## 演示

```text
┌─────────────────────────────────┐
│   🚀 Network Speed Test CLI     │
│   极简网速测试工具 · 无广告 · 即测即得  │
└─────────────────────────────────┘

  ┌──────────────────────────────────────┐
  │  ⬇️  下载速度                        │
  │                                      │
  │     ↗    85.30 Mbps                 │
  │                                      │
  │  [█████████████░░░░░░░░░░░]          │
  │  0        100       200 Mbps         │
  └──────────────────────────────────────┘

📊 测速结果
┌──────────────┬─────────────────────┐
│ 指标          │ 结果                 │
├──────────────┼─────────────────────┤
│ 📡 服务器     │ Shanghai             │
│ ⚡ 延迟       │ 15.20 ms             │
│ ⬇️  下载      │ 85.30 Mbps           │
│ ⬆️  上传      │ 42.10 Mbps           │
└──────────────┴─────────────────────┘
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

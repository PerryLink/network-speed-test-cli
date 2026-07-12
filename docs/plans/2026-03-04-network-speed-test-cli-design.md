# Network Speed Test CLI - 设计文档

**日期:** 2026-03-04
**版本:** 0.1.0
**状态:** 已批准

## 1. 项目概述

### 1.1 项目身份
- **项目名称:** `network-speed-test-cli`
- **命令名称:** `speedtest` 或 `nst`
- **一句话描述:** 极简网速测试 CLI 工具,解决网页版测速广告多、加载慢的问题
- **目标用户:** Python 开发者、CLI 工具用户、技术极客

### 1.2 核心价值
- **核心痛点:** 网页版测速工具广告多、加载慢、体验差
- **解决方案:** 命令行一键测速,提供 Ping、下载、上传三个核心数据
- **视觉亮点:** 终端里的半圆形 ASCII 仪表盘动画,指针随速度飙升而转动,带来赛车加速的快感

## 2. 技术架构

### 2.1 实现方案
采用**轻量级实现方案**,平衡功能性和简洁性。

### 2.2 技术栈
- **核心依赖:**
  - `speedtest-cli` (^2.1.3) - 网速测试核心库
  - `rich` (^13.7.0) - 终端 UI 和动画
- **开发工具:**
  - Poetry - 依赖管理和打包
  - Python 3.8+ - 运行环境

### 2.3 项目结构
```
network-speed-test-cli/
├── src/
│   └── network_speed_test_cli/
│       ├── __init__.py          # 包初始化
│       ├── __main__.py          # 程序入口
│       ├── cli.py               # 交互式菜单
│       ├── speedtest.py         # 测速核心逻辑
│       ├── display.py           # ASCII 仪表盘渲染
│       └── utils.py             # 工具函数
├── tests/
│   └── __init__.py
├── docs/
│   └── plans/
├── .gitignore
├── LICENSE
├── README.md
├── pyproject.toml
└── poetry.lock
```

## 3. 核心模块设计

### 3.1 模块职责

#### `__main__.py` - 程序入口
- 初始化 CLI 应用
- 调用 `cli.py` 的主菜单函数
- 处理全局异常

#### `cli.py` - 交互式菜单
- 使用 `rich.prompt.Prompt` 显示菜单
- 菜单选项:
  1. 完整测速 (Ping + 下载 + 上传)
  2. 仅测试 Ping
  3. 仅测试下载速度
  4. 仅测试上传速度
  5. 退出
- 调用 `speedtest.py` 执行测速
- 调用 `display.py` 显示结果

#### `speedtest.py` - 测速核心
- 封装 `speedtest-cli` 库
- 提供简洁的接口:
  - `test_ping()` - 测试延迟
  - `test_download()` - 测试下载速度
  - `test_upload()` - 测试上传速度
  - `test_all()` - 完整测速
- 返回标准化的数据结构

#### `display.py` - 视觉展示
- 使用 `rich.live.Live` 实现实时动画
- 渲染半圆形 ASCII 仪表盘
- 指针根据速度值动态旋转
- 显示实时数字和单位 (Mbps/ms)

#### `utils.py` - 工具函数
- 友好的错误处理和提示
- 数据格式化 (Mbps, ms)
- 速度值到仪表盘角度的转换

### 3.2 核心接口设计

#### `speedtest.py` 接口
```python
def test_ping() -> dict:
    """测试网络延迟
    返回: {"ping": 15.2, "unit": "ms"}
    """

def test_download() -> dict:
    """测试下载速度
    返回: {"download": 85.3, "unit": "Mbps"}
    """

def test_upload() -> dict:
    """测试上传速度
    返回: {"upload": 42.1, "unit": "Mbps"}
    """

def test_all() -> dict:
    """完整测速
    返回: {"ping": 15.2, "download": 85.3, "upload": 42.1}
    """
```

#### `display.py` 接口
```python
def show_gauge(speed: float, max_speed: float = 100) -> None:
    """实时显示半圆形仪表盘动画

    参数:
        speed: 当前速度值
        max_speed: 仪表盘最大刻度
    """

def show_result(data: dict) -> None:
    """显示最终测速结果

    参数:
        data: 测速结果字典
    """
```

## 4. 数据流设计

### 4.1 用户交互流程
```
用户启动 CLI (speedtest 或 nst)
    ↓
显示交互式菜单
    ↓
用户选择测试类型 (1-5)
    ↓
调用 speedtest.py 执行测速
    ↓
display.py 实时显示动画仪表盘
    ↓
显示最终结果
    ↓
返回菜单 / 退出
```

### 4.2 数据结构
```python
# 测速结果
{
    "ping": float,      # 延迟 (ms)
    "download": float,  # 下载速度 (Mbps)
    "upload": float     # 上传速度 (Mbps)
}
```

## 5. 视觉设计

### 5.1 ASCII 仪表盘风格
采用**半圆形速度表**设计,类似汽车仪表盘:

```
    ╭─────────────────────╮
    │   ╭───────────╮     │
    │  ╱     85    ╲    │
    │ │    Mbps     │   │
    │  ╲___________╱    │
    │      ↗            │
    ╰─────────────────────╯
  0              50            100
```

### 5.2 动画效果
- 指针从左到右旋转,角度对应速度值
- 数字实时更新
- 使用 `rich.live.Live` 实现流畅动画

## 6. 错误处理策略

### 6.1 错误类型

**网络错误:**
- 无法连接到测速服务器
- 网络超时
- 显示: `❌ 网络连接失败,请检查您的网络设置`

**依赖错误:**
- `speedtest-cli` 未安装或版本不兼容
- 显示: `❌ 缺少必要的依赖,请运行: pip install speedtest-cli`

**测速失败:**
- 测速过程中断
- 服务器返回异常数据
- 显示: `❌ 测速失败,请稍后重试`

### 6.2 实现方式
- 使用 `rich.console.Console` 显示友好的错误信息
- 使用红色 `[red]` 标记错误,黄色 `[yellow]` 标记警告
- 不显示原始 traceback,保持界面简洁
- 提供可能的解决方案

## 7. 打包和部署

### 7.1 pyproject.toml 配置
```toml
[tool.poetry]
name = "network-speed-test-cli"
version = "0.1.0"
description = "极简网速测试 CLI 工具"
authors = ["PerryLink <novelnexusai@outlook.com>"]
readme = "README.md"
packages = [{include = "network_speed_test_cli", from = "src"}]

[tool.poetry.dependencies]
python = "^3.8"
speedtest-cli = "^2.1.3"
rich = "^13.7.0"

[tool.poetry.scripts]
speedtest = "network_speed_test_cli.__main__:main"
nst = "network_speed_test_cli.__main__:main"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

### 7.2 安装方式

**开发安装:**
```bash
poetry install
poetry run speedtest
```

**用户安装:**
```bash
pip install network-speed-test-cli
speedtest  # 或 nst
```

**发布到 PyPI:**
```bash
poetry build
poetry publish
```

## 8. MVP 范围

### 8.1 核心功能 (Must-Have)
- ✅ 封装 `speedtest-cli` 库
- ✅ 提供 Ping、下载、上传三个核心测试
- ✅ 交互式菜单选择测试类型
- ✅ 半圆形 ASCII 仪表盘动画
- ✅ 友好的错误提示
- ✅ Poetry 打包和 PyPI 发布

### 8.2 暂不开发 (Nice-to-Have)
- ❌ 图形界面 (GUI)
- ❌ 配置文件持久化
- ❌ 多语言支持
- ❌ 历史记录功能
- ❌ 测速服务器选择
- ❌ 导出结果到文件

## 9. 成功标准

### 9.1 功能标准
- 用户可以通过简单的命令启动测速
- 测速结果准确可靠
- 动画流畅,视觉效果震撼
- 错误提示清晰友好

### 9.2 性能标准
- 安装包大小 < 10MB
- 启动时间 < 1 秒
- 测速时间与 `speedtest-cli` 原生相当

### 9.3 用户体验标准
- 无需阅读文档即可上手
- 界面简洁美观
- 操作流畅无卡顿

## 10. 下一步行动

1. ✅ 完成设计文档
2. ⏭️ 创建实现计划 (调用 writing-plans 技能)
3. ⏭️ 初始化项目结构
4. ⏭️ 实现核心模块
5. ⏭️ 测试和优化
6. ⏭️ 编写 README 和文档
7. ⏭️ 发布到 PyPI

---

**设计批准:** ✅ 用户已批准
**下一步:** 调用 writing-plans 技能创建详细实现计划

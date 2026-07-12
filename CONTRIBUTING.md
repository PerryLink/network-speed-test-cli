# Contributing to network-speed-test-cli

Thank you for your interest in this project!

## Project Status

This is a **personal project** maintained by a single developer. It is primarily built for my own use and learning purposes. While I welcome bug reports and suggestions, active contributions via pull requests may be reviewed infrequently.

---

## Reporting Issues

If you find a bug or have a feature suggestion, please [open an issue](https://github.com/PerryLink/network-speed-test-cli/issues) and include:

- A clear and descriptive title
- Steps to reproduce the problem
- Expected behavior vs. actual behavior
- Your environment: OS, Python version, package version
- Any relevant error output (paste the full traceback)

---

## Development Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/PerryLink/network-speed-test-cli
   cd network-speed-test-cli
   ```

2. **Install Poetry** (if not already installed)

   ```bash
   pip install poetry
   ```

3. **Install dependencies**

   ```bash
   poetry install
   ```

4. **Run the tool locally**

   ```bash
   poetry run nst
   ```

5. **Run the test suite**

   ```bash
   poetry run pytest
   ```

---

## Code Style

This project follows [PEP 8](https://peps.python.org/pep-0008/) — the official Python style guide.

Key points:

- Indent with **4 spaces** (no tabs)
- Maximum line length: **88 characters**
- Use descriptive variable and function names (snake_case)
- Keep functions small and focused on a single responsibility
- Add a blank line between top-level definitions

You can check your code style with:

```bash
pip install pycodestyle
pycodestyle src/
```

---

## Pull Request Workflow

Since this is a personal project, PRs are not expected. However, if you do want to submit one:

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/your-feature-name`
3. Make your changes with clear, focused commits
4. Ensure the test suite passes: `poetry run pytest`
5. Open a Pull Request with a clear description of what you changed and why

Please keep PRs small and focused on a single concern.

---

## License

By contributing, you agree that your contributions will be licensed under the [Apache License 2.0](LICENSE).

Copyright 2026 PerryLink (novelnexusai@outlook.com)

---

# 贡献指南（中文）

感谢你对本项目感兴趣！

## 项目状态

这是一个**个人项目**，由单一开发者维护，主要用于自用和学习目的。欢迎提交 Bug 报告和建议，但 Pull Request 的审查可能不会很及时。

---

## 报告问题

如果你发现 Bug 或有功能建议，请[提交 Issue](https://github.com/PerryLink/network-speed-test-cli/issues)，并包含以下信息：

- 清晰的标题
- 复现步骤
- 期望行为 vs 实际行为
- 你的环境：操作系统、Python 版本、包版本
- 相关的错误输出（粘贴完整的错误信息）

---

## 开发环境搭建

1. **克隆仓库**

   ```bash
   git clone https://github.com/PerryLink/network-speed-test-cli
   cd network-speed-test-cli
   ```

2. **安装 Poetry**（如未安装）

   ```bash
   pip install poetry
   ```

3. **安装依赖**

   ```bash
   poetry install
   ```

4. **本地运行工具**

   ```bash
   poetry run nst
   ```

5. **运行测试**

   ```bash
   poetry run pytest
   ```

---

## 代码规范

本项目遵循 [PEP 8](https://peps.python.org/pep-0008/) Python 官方代码风格规范：

- 使用 **4 个空格**缩进（不使用 Tab）
- 每行最大长度：**88 个字符**
- 使用具有描述性的变量和函数名（snake_case 命名）
- 保持函数小而专注，每个函数只做一件事
- 顶级定义之间保留一个空行

检查代码风格：

```bash
pip install pycodestyle
pycodestyle src/
```

---

## Pull Request 流程

由于这是个人项目，通常不期望外部贡献。如果你确实想提交 PR：

1. Fork 本仓库
2. 创建功能分支：`git checkout -b feat/your-feature-name`
3. 提交清晰、专注的 commit
4. 确保测试通过：`poetry run pytest`
5. 发起 Pull Request，并清晰描述你的修改内容和原因

请保持 PR 小而专注，每个 PR 只解决一个问题。

---

## 许可证

提交贡献即表示你同意，你的贡献将以 [Apache License 2.0](LICENSE) 协议开源。

Copyright 2026 PerryLink (novelnexusai@outlook.com)

# Agent Skill Hub（智能体技能中心）

一个用 GitHub 统一维护、检索和安装 Agent Skills 的仓库。同一份 `SKILL.md` 尽可能同时供以下客户端使用：

- OpenAI Codex
- Claude Code
- DeepSeek Harness（DSH）

仓库里的 Skill 是可执行指令，安装前应像审查代码一样审查其 `SKILL.md`、脚本和引用资源。

## Codex Skill 按需安装

选一个 Skill，复制对应的一行命令到终端运行。两个都想用时，分别运行两条即可。每条命令都能在首次使用时直接运行，会自动下载 Skill Hub 工具并安装所选 Skill。

适用环境：macOS 或 Linux，已安装 Bash、curl 和 Python 3，并能访问 GitHub。

### 一键安装阿里巴巴 Java 开发规范

适合按阿里巴巴开发手册编写或审查 Java / Spring 代码、MySQL 设计和接口文档。

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/wanbo813775/skill-hub/main/scripts/install-cli.sh | bash && "$HOME/.local/bin/skill" install alibaba-java-guidelines --target codex'
```

安装后，在 Java 项目的 Codex 对话框发送 `$alibaba-java-guidelines 请按阿里巴巴开发规范审查当前代码`。

### 一键安装 study

适合学习开源项目源码。先看架构图和入口，再按功能沿调用链逐个读文件。

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/wanbo813775/skill-hub/main/scripts/install-cli.sh | bash && "$HOME/.local/bin/skill" install study --target codex'
```

安装后，用 Codex 打开想读的项目，在对话框发送 `用 $study 带我读这个项目`。

首次带读会在学习项目根目录的 `AGENTS.md` 加入续读指引。以后在同一项目开新对话，发送 **继续** 即可接着读。进度按项目根目录的实际路径保存在本机，移动项目后会被识别为另一份项目。

### 首次安装实测

两个平台均分别原样运行了上面的两条命令。每次都从空白用户目录开始，无需预装 Skill Hub、克隆仓库或修改 `PATH`。每条命令都从 GitHub 下载了工具，并且只安装了所选 Skill。

| 测试环境 | 阿里巴巴 Java 开发规范 | study 源码带读 |
|---|---|---|
| macOS 26.5.2（Apple Silicon，Python 3.9.6，独立临时用户目录） | 安装成功，10 个文件全部匹配 | 安装成功，3 个文件全部匹配 |
| Linux（Debian Bookworm 容器，Python 3.13.11，全新普通用户） | 安装成功，10 个文件全部匹配 | 安装成功，3 个文件全部匹配 |

文件核对范围为 `~/.agents/skills/<技能名>/` 下的全部文件，逐一比对 SHA-256，匹配[实测时的仓库版本 `0b11e81`](https://github.com/wanbo813775/skill-hub/tree/0b11e817598d019d0df7fdb083087451feea7719)。

## 仓库结构

```text
skill-hub/
├── registry.json              # Skill 索引
├── skills/                    # Skill 源码，一份源码供多个客户端使用
│   └── <skill-name>/
│       ├── SKILL.md           # 唯一必需入口
│       ├── manifest.yaml      # Skill Hub 元数据
│       ├── agents/            # 可选的客户端元数据
│       └── references/        # 按需读取的参考资料
├── scripts/
│   ├── skill                  # 完整 CLI
│   ├── skill.sh               # 兼容入口
│   ├── install.sh             # 简化安装入口
│   ├── install-cli.sh         # 从 GitHub 安装全局 CLI
│   ├── list.sh                # 简化查询入口
│   └── validate.sh            # 简化校验入口
└── .github/workflows/
    └── validate-skills.yml
```

每个 Skill 必须位于 `skills/<skill-name>/SKILL.md`，并在 YAML frontmatter 中只依赖跨平台共有的必需字段：

```yaml
---
name: example-skill
description: 说明这个 Skill 能做什么，以及 Agent 应在什么情况下使用它。
---
```

## 远程安装（推荐）

不需要克隆本仓库。先安装全局 CLI：

```bash
curl -fsSL https://raw.githubusercontent.com/wanbo813775/skill-hub/main/scripts/install-cli.sh | bash
```

如果终端提示 `skill` 命令不存在，将 `~/.local/bin` 加入 `PATH`：

```bash
export PATH="$HOME/.local/bin:$PATH"
```

之后可以在任意目录运行：

```bash
skill list
skill search 阿里巴巴
skill install alibaba-java-guidelines --target codex
```

`skill` 会自动从 GitHub 读取最新索引，并只安装选中的 Skill。以后更新时运行：

```bash
skill update alibaba-java-guidelines --target codex
```

重新执行 CLI 安装命令即可更新 `skill` 命令本身。

## 本地仓库开发

克隆仓库后，可直接运行内置 CLI 来开发和校验 Skill：

```bash
./scripts/skill list
./scripts/skill search 阿里巴巴
./scripts/skill info alibaba-java-guidelines
./scripts/skill validate
```

安装到当前用户：

```bash
./scripts/skill install alibaba-java-guidelines --target codex
./scripts/skill install alibaba-java-guidelines --target claude
./scripts/skill install alibaba-java-guidelines --target deepseek
./scripts/skill install alibaba-java-guidelines --target all
```

安装到某个项目：

```bash
./scripts/skill install alibaba-java-guidelines \
  --target all \
  --scope project \
  --project-dir /path/to/project
```

目标目录：

| 目标客户端 | 用户级 | 项目级 |
|---|---|---|
| Codex | `~/.agents/skills` | `<project>/.agents/skills` |
| Claude Code | `~/.claude/skills` | `<project>/.claude/skills` |
| DeepSeek Harness | `~/.dsh/skills` | `<project>/.dsh/skills` |

已有同名目录时，安装器默认拒绝覆盖。确认需要替换时使用 `update`，或在 `install` 上显式传入 `--force`：

```bash
./scripts/skill update alibaba-java-guidelines --target codex
```

卸载需要显式确认：

```bash
./scripts/skill uninstall alibaba-java-guidelines --target codex --yes
```

## 新增 Skill

1. 新建 `skills/<name>/SKILL.md`；只有真正需要时才增加 `scripts/`、`references/` 或 `assets/`。
2. 新建 `manifest.yaml`，记录版本、作者、目标客户端和标签。
3. 在 `registry.json` 中登记相同的名称、版本、路径和目标客户端。
4. 执行 `./scripts/skill validate <name>`。
5. 提交代码；GitHub Actions 会再次校验整个仓库。

名称必须使用小写字母、数字和连字符，最长 64 个字符。`description` 应同时说明 Skill 做什么以及何时使用。

## 兼容性原则

- 共享层只依赖 `SKILL.md` 的 `name` 和 `description`。
- 客户端专属配置放在独立目录中，不能改变其他客户端理解核心 Skill 的方式。
- 详细规则按需放入 `references/`，避免把所有内容塞进入口文件。
- 可重复、需要确定性的操作才放入 `scripts/`，并在提交前真实运行验证。

当前路径约定参考 [OpenAI Skills 文档](https://learn.chatgpt.com/docs/build-skills)、[Claude Agent Skills 文档](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) 和 [DeepSeek Harness Skills 文档](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md)。

## 开源许可

[MIT](LICENSE)

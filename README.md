# Agent Skill Hub（智能体技能中心）

一个用 GitHub 统一维护、检索和安装 Agent Skills 的仓库。同一份 `SKILL.md` 尽可能同时供以下客户端使用：

- OpenAI Codex
- Claude Code
- DeepSeek Harness（DSH）

仓库里的 Skill 是可执行指令，安装前应像审查代码一样审查其 `SKILL.md`、脚本和引用资源。

## 按客户端安装

选择你的客户端：[Codex](#codex-skill-按需安装) · [DeepSeek Harness](#deepseek-harness-按需安装) · [Claude Code](#claude-code-按需安装) · [网页版 ChatGPT](#网页版-chatgpt)

实测结果：[首次安装实测](#首次安装实测) · [实际调用与续读实测](#实际调用与续读实测)

选一个 Skill，复制对应的一行命令到终端运行。两个都想用时，分别运行两条即可。每条命令都能在首次使用时直接运行，会自动下载 Skill Hub 工具并安装所选 Skill。

适用环境：macOS 或 Linux，已安装 Bash、curl 和 Python 3，并能访问 GitHub。

## Codex Skill 按需安装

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

## DeepSeek Harness 按需安装

默认安装到 `~/.dsh/skills/`。如果配置了 `DSH_HOME`，则安装到该目录下的 `skills/`。[DeepSeek Harness 文件系统说明](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.zh.md)

**阿里巴巴 Java 开发规范**

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/wanbo813775/skill-hub/main/scripts/install-cli.sh | bash && "$HOME/.local/bin/skill" install alibaba-java-guidelines --target deepseek'
```

**study 源码带读**

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/wanbo813775/skill-hub/main/scripts/install-cli.sh | bash && "$HOME/.local/bin/skill" install study --target deepseek'
```

在 Harness 中打开项目，发送 `用 alibaba-java-guidelines 审查当前 Java 代码` 或 `用 study 带我读这个项目`。

## Claude Code 按需安装

以下命令安装到 `~/.claude/skills/`，供本机 Claude Code 使用。[Claude Code Skills 文档](https://code.claude.com/docs/en/skills)

**阿里巴巴 Java 开发规范**

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/wanbo813775/skill-hub/main/scripts/install-cli.sh | bash && "$HOME/.local/bin/skill" install alibaba-java-guidelines --target claude'
```

**study 源码带读**

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/wanbo813775/skill-hub/main/scripts/install-cli.sh | bash && "$HOME/.local/bin/skill" install study --target claude'
```

在项目的 Claude Code 对话中输入 `/alibaba-java-guidelines 审查当前 Java 代码` 或 `/study 带我读这个项目`。下次可用 `/study 继续` 显式恢复进度。

## 首次安装实测

三个客户端的两条一键安装命令均在 macOS 和 Linux 上分别运行过，**12 次首次安装全部通过**。每次都从空白用户目录原样运行一条命令，自动下载 Skill Hub，并仅将所选 Skill 安装到对应客户端目录。

| 客户端 | 实测安装目录 | macOS | Linux | 实测仓库版本 |
|---|---|---|---|---|
| Codex | `~/.agents/skills/` | 两个 Skill 均通过 | 两个 Skill 均通过 | [`0b11e81`](https://github.com/wanbo813775/skill-hub/tree/0b11e817598d019d0df7fdb083087451feea7719) |
| DeepSeek Harness | `~/.dsh/skills/` | 两个 Skill 均通过 | 两个 Skill 均通过 | [`457ae3c`](https://github.com/wanbo813775/skill-hub/tree/457ae3cfc46f76c0f433ea64444272d2bbe1b8d4) |
| Claude Code | `~/.claude/skills/` | 两个 Skill 均通过 | 两个 Skill 均通过 | [`457ae3c`](https://github.com/wanbo813775/skill-hub/tree/457ae3cfc46f76c0f433ea64444272d2bbe1b8d4) |

**验证范围为首次安装和文件完整性。** 每次均核对目标目录，并逐文件比对 SHA-256。阿里巴巴 Java 开发规范的 10 个文件、study 源码带读的 3 个文件均与对应仓库版本一致。

macOS 测试使用 26.5.2（Apple Silicon、Python 3.9.6）和独立临时用户目录。Linux 测试使用 Debian Bookworm 容器（Python 3.13.11）和全新普通用户。

## 实际调用与续读实测

**Codex 已验证：在同一项目开一个全新对话，只说“继续”，study 就能从调用链里的下一个文件接着讲。** 本轮在 macOS 上使用一个三文件 Java 示例项目测试。

| 客户端 | 两个 Skill 的实际调用 | 新对话只说“继续” |
|---|---|---|
| Codex CLI | 两项通过。阿里巴巴规范读取了 Java 参考资料，指出 `new BigDecimal(0.9)` 会把浮点近似值带入金额计算；study 画出了调用链并逐个文件带读。 | 通过。从 `Main.java` 接着讲 `Quote.java`。 |
| DeepSeek Harness | 加载器读到了两份 Skill 指令。发起对话时返回 `MISSING_CREDENTIAL`，两项任务均待配置模型凭据后验证。 | 待验证 |
| Claude Code | 客户端识别了 `/alibaba-java-guidelines` 和 `/study`。分别调用时均返回 `Not logged in`，两项任务均待登录后验证。 | 待验证 |

Codex 的实测调用链是 `Main.java#main → Quote.java#price → Discount.java#apply`。讲完第一份文件时，本机记录为已读 1/3。随后启动会话 ID 不同的新对话，唯一输入是 `继续`。Codex 读取该项目的进度，讲解第二份文件 `Quote.java#price`，并将进度更新为已读 2/3。

## 网页版 ChatGPT

支持自定义 Skill 的工作区可在侧栏打开 **Plugins → Skills → Add → Upload from your computer**。在 GitHub 选择 **Code → Download ZIP**，解压后取出所需的单个 Skill，按上传界面的要求提交。该入口面向符合条件的 Business、Enterprise、Healthcare 和 Edu 用户，取决于工作区设置。具体资格与上传步骤见 [OpenAI 官方说明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)。

- **阿里巴巴 Java 开发规范**：使用 `skills/alibaba-java-guidelines/`，保留 `SKILL.md` 和 `references/`。在对话里提供要审查的代码，再说“按阿里巴巴 Java 开发规范审查这段代码”。
- **study 源码带读**：使用 `skills/study/`，保留 `SKILL.md` 和 `scripts/`。再提供要学习的项目源码，说“先画项目结构图，再带我逐个文件读”。如果账号没有 Skill 上传入口，也可以在普通对话里附上 `SKILL.md` 和相关源码，请 ChatGPT 按这份说明讲解。

**study 的跨对话续读条件**：本地版用 Python 运行 `scripts/progress.py`，把进度按项目根目录的实际路径保存在本机。单说“继续”还需要客户端加载学习项目的 `AGENTS.md` 指引。换电脑或移动项目目录会中断这条关联。普通网页对话无法直接读取这份本机记录；在网页上学习时，可以在结束前请它列出“项目版本、当前功能、已读文件、下一文件”，下次把这份进度摘要和对应源码一起交给新对话。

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

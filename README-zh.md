<p align="center">
  <img src="assets/logo.svg" width="128" height="128" alt="hot-readme 标志：一页 README，右上角正在燃烧">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Jialiang6/hot-readme?label=license&color=FF4B24&style=flat-square" alt="MIT 许可证"></a>
</p>

# hot-readme

**你的 README 只有十秒。让这十秒不白费。**

hot-readme 是一个面向维护者的 AI skill，把 README 变成清晰的第一步：
这是什么、给谁用、怎么试，以及凭什么信任它。它不会编造基准测试、下载量或用户评价。

<p>
  <a href="#安装"><img src="assets/install-cta.png" width="260" alt="安装这个 skill"></a>
</p>

[English](README.md) · [安装](#安装) · [它改变了什么](#它改变了什么) · [工作原理](#工作原理) · [文档](#文档)

它覆盖 CLI 工具、库、应用、agent 插件和 skill、框架以及模型。
纯 Markdown 加一个 Python 脚本；任何能读取 `SKILL.md` 的 agent 都可以使用。

## 安装

前置条件：将 `SKILLS_DIR` 设为你的 agent 读取 skills 的目录，并准备好 Python 3
来运行审计脚本。

```bash
git clone https://github.com/Jialiang6/hot-readme.git
cd hot-readme
cp -r skills/hot-readme "$SKILLS_DIR"/
python3 skills/hot-readme/scripts/audit_readme.py --help
```

预期看到审计脚本的用法说明，并以退出码 `0` 结束。下一步：[使用这个 skill](#使用它)。

或者直接把 [`SKILL.md`](skills/hot-readme/SKILL.md) 和它的
`references/` 文件夹交给你的 agent。不需要安装其他东西。

## 使用它

让 agent 编写或重写 README：

```text
Write a README for this project. Use the hot-readme skill.
```

或者让它处理现有文件：

```text
Audit README.md with hot-readme and fix every failure.
```

预期得到一个改写后的 `README.md`、一份简体中文 `README-zh.md`，以及一份简短的缺口报告
和缺失的佐证素材清单。如果仓库是只读的，skill 会返回这两份
Markdown 文件，而不是写入文件。

你也可以自己运行机械检查：

```bash
python3 skills/hot-readme/scripts/audit_readme.py README.md
python3 skills/hot-readme/scripts/audit_readme.py README.md --json
```

脚本在没有任何失败时以 `0` 退出，发现失败时以 `1` 退出，文件不存在时以
`2` 退出。它不访问网络，也不运行任何项目命令。它在这个仓库上的输出：

```text
$ python3 skills/hot-readme/scripts/audit_readme.py README-zh.md
README-zh.md: PASS (0 fail, 0 warning)
  stats: 172 lines, 10 H2 sections, 6 code blocks, 1 badges, 4 images, 0 author TODOs
```

## 它改变了什么

大多数 README 以使命宣言和功能列表开篇，这通常不是访客需要的东西。他们往往只问
四个更简单的问题：这是什么、适合我吗、怎么试、凭什么信任？这个 skill 围绕这些
问题重建页面。

![示意图：一堆文字把答案埋了起来，而改写后的首屏先给出这是什么、怎么试、佐证以及文档入口](assets/first-screen.png)

*这是方法的示意图，不是产品截图：答案移到顶部，第一步操作也随之前置。*

- 默认用英文编写主 `README.md`，并提供完整的 `README-zh.md` 中文翻译，两个文件顶部互相链接。
- 开篇给出面向明确读者的具体结果，而不是口号。
- 在靠近顶部的位置提供一条经过验证、通往首次成功的路径。
- 先展示真实结果，再解释项目如何工作。
- 链接到更深入的文档，而不是把手册粘贴进 README。
- 涉及代码时，明确说明权限、限制和许可证。
- 缺少佐证时，给作者留下说明，而不是编造数字。

README 救不了一个没人需要的产品。它能让有用的项目更容易被理解、试用和推荐。
这正是这个 skill 关注的部分。

## 工作原理

这个 skill 每次都遵循同样的五个步骤：

1. **先收集事实。** 阅读清单、入口、示例、文档、许可证、截图和现有 README。只有可验证的事实才会进入草稿。
2. **判断项目类型。** 从六种原型中选择一种，并判断成熟度。原型决定章节顺序和长度，而不是所有项目套同一个模板。
3. **编写页面。** 按参考文档中的规则起草开篇、快速开始、佐证、解释、文档导航和信任章节。如果开篇只有标题和段落，就从项目自身的主题出发构建紧凑的视觉标识，而不是假设固定的横幅或素材路径。
4. **检查结果。** 运行每一条能运行的命令，验证每一个相对路径，并通过审计脚本。
5. **评分并修改。** 十分制评分表决定草稿是否可以交付。分数低就修改；缺失的证据会被报告出来，而不是隐藏。

如果模型能可靠地遵循参考文档，就会使用完整手册。较小的模型或赶时间的模型
可以使用 `SKILL.md` 里的 Lite Path：固定的骨架、明确的回退规则，以及同样严格的
检查。质量门槛不变。

## 权限与安全

- 起草之前，skill 会读取目标仓库的清单、文档、现有 README 和素材。
- 它会在该仓库内写入 `README.md`、`README-zh.md` 以及可选的视觉素材。你的 agent
  的文件权限和审批提示依然生效。
- 自带的审计脚本离线且只读：不访问网络，也不运行项目命令。
- skill 不编造佐证。如果缺少截图、终端记录或基准测试，它会留下仅作者可见的 HTML
  注释，并在最终报告中列出缺口。
- 这里没有任何遥测或托管服务；这个 skill 就是纯 Markdown、本地视觉素材和一个
  Python 脚本。

## 质量门槛

每个结果都必须通过以下检查：

- 不编造数字、基准测试、用户评价或兼容性声明。
- 不向读者展示未填写的模板文字。缺失的素材会得到仅作者可见的注释，并在最终报告中列出。
- 提供一条推荐的首次成功路径，包含前置条件和预期结果。
- 首个代码块出现在 README 的前三分之一。
- 徽章不超过四个，且每个都来自真实来源。
- 首屏有经过设计的视觉标识，任何生成的示意图都标明为示意，而不是伪装成真实截图。
- 主 README 默认使用英文，并在 `README-zh.md` 中提供互链的中文翻译。
- 每个相对链接和图片路径都存在。
- 审计脚本对两份 README 文件都报告零失败。
- 十分制评审至少得到八分，其中定位、快速开始和真实性必须通过。

## 局限

审计脚本只检查机械规则，不判断含义。它无法判断一个声明是否真实、截图是否最新，
或所选结构是否适合读者。这些判断留给 agent 和作者，依据评分表以及仓库自身的事实。

这个 skill 不编造截图、基准测试或外部背书。它可以创建原创标志和解释性示意图，
但真实的产品截图必须来自运行中的产品。如果仓库还没有佐证素材，skill 会标出缺口，
并描述最小化的真实示例。

## 文档

| 我想要... | 阅读... |
|---|---|
| 理解这些规则背后的研究 | [七个 README 的案例研究](skills/hot-readme/references/case-study.md) |
| 为我的项目类型选择结构 | [项目原型](skills/hot-readme/references/archetypes.md) |
| 设计封面和原创视觉标识 | [视觉标识](skills/hot-readme/references/visual-identity.md) |
| 查看逐节的写作模式 | [写作手册](skills/hot-readme/references/playbook.md) |
| 给 README 评分并运行最终检查清单 | [质量门槛](skills/hot-readme/references/quality-gate.md) |
| 跟着一个完整示例操作 | [最小 CLI README](skills/hot-readme/examples/minimal-cli.md) |
| 阅读完整的 agent 指令 | [SKILL.md](skills/hot-readme/SKILL.md) |
| 检查机械校验规则 | [audit_readme.py](skills/hot-readme/scripts/audit_readme.py) |

## 参与贡献

欢迎在 [Jialiang6/hot-readme](https://github.com/Jialiang6/hot-readme) 提交 issue 和
pull request。对 skill 规则的改动请放在 `skills/hot-readme/` 内，并在提交 pull request
前对两份 README 文件运行审计脚本：

```bash
python3 skills/hot-readme/scripts/audit_readme.py README.md
python3 skills/hot-readme/scripts/audit_readme.py README-zh.md
```

## 许可证

MIT 许可证。完整文本见 [LICENSE](LICENSE)。

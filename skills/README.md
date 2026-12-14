# 设计技能目录

目录初始版本：`0.1.0-draft.2`；当前状态：`REVIEW_CANDIDATE`。这里是技能的创作与审阅目录，不是已安装清单或正式技能发行包。

[两项原创技能](#本仓库新增的原创技能)以各包的中文正文为准。下方另列[既有能力](#已有能力的复用边界)、[接入与回退](#接入更新与回退)和[未验证项](#还缺什么)。

**Skills directory** — This authoring and review index started at `0.1.0-draft.2` and remains a `REVIEW_CANDIDATE`. The [two original skills](#本仓库新增的原创技能) have authoritative Chinese instructions in their respective packages. The [capability inventory](#已有能力的复用边界), [integration and rollback notes](#接入更新与回退) and [evidence gaps](#还缺什么) describe scope. This directory records neither installations nor a formal release.

2026-11-06 草案增补，2026-11-17 整合准备提交：`design-direction-review` 候选元数据更新至 `0.1.0-draft.3`，增加按需读取的排版、密度与局部润色参考；另一个技能与仓库版本不变。来源固定在 [S25–S26](../references/sources.md#s25)，不安装第三方整包。新增 [视觉方向记录](../templates/visual-direction-record.md) 与 [历史验证与本次整合记录](../reviews/2026-11-06-visual-craft.md)；下面 2026-10-26 的能力盘点保留其历史范围。

2026-11-25，`adaptive-ui-review` 候选元数据更新至 `0.1.0-draft.3`。电视任务按远距布局与遥控焦点选择该技能，单纯的海报配色评审留在视觉方向审阅。见[技能边界案例](review-cases.md)。完整 TV01–TV12 排查表见[电视设计与排查附页](../templates/tv-design-review.md)。

2026-12-01，`design-direction-review` 候选元数据更新至 `0.1.0-draft.4`。[图标与文字的可选案例](design-direction-review/references/visual-craft.md#什么时候可以用图标替代文字)说明如何判断按钮的动作和对象能否被认出，以及如何核对键盘提示和窄屏大字下的空间代价。

## 本仓库新增的原创技能

| 入口 | 解决的问题 | 不负责的事 |
| --- | --- | --- |
| [design-direction-review](design-direction-review/SKILL.md) | 从受众、任务、品牌与实际证据判断视觉层级、设计语言和候选方向；区分可用性问题、视觉不一致和审美偏好 | 不自动重做已批准设计，不代替正式无障碍审计，不把建议当实现 |
| [adaptive-ui-review](adaptive-ui-review/SKILL.md) | 审阅窗口、内容与输入变化时的布局、导航和状态连续性，包括电视远距布局、遥控焦点与返回 | 不自动迁移 SDK、修改构建配置或操作设备，不凭截图签署运行通过 |

两个技能都是本仓库原创方法，不是从第三方插件或 SDK 导出的文件。它们没有脚本、MCP 依赖、模型设置或自动委派要求；单独的技能文件夹包含其所需本地说明，不依赖私人路径、账户或笔记。技能文本、引用说明和界面描述元数据按 CC BY 4.0 提供；每个包附带许可原文，SKILL.md 保留署名与来源，范围见 [许可说明](../LICENSE-NOTICE.md)。

**Choosing a review**

- [design-direction-review](design-direction-review/SKILL.md) compares visual hierarchy and direction against the task, audience, brand and available evidence. It distinguishes task obstacles, deviations from approved designs and preferences. Review alone grants no approval to redesign existing work and cannot replace a formal accessibility audit. A recommendation does not establish that a change was implemented. Separately authorized changes follow the project workflow. The 2026-11-06 draft prepared for integration on 2026-11-17 updated this candidate to `0.1.0-draft.3` for typography, density and local refinement. See [S25–S26](../references/sources.md#s25), the [visual record](../templates/visual-direction-record.md) and [scoped review](../reviews/2026-11-06-visual-craft.md). No third-party package was installed. The other skill and repository version were unchanged in that update.
- [adaptive-ui-review](adaptive-ui-review/SKILL.md) covers layout, navigation and state across changes in window, content or input. The review does not automatically migrate SDKs, change build settings or operate devices. Screenshots cannot certify runtime behavior. The 2026-11-25 candidate update to `0.1.0-draft.3` covers TV viewing distance, remote focus and return paths. Poster color alone belongs to visual review. See the [boundary cases](review-cases.md) and [TV01–TV12 worksheet](../templates/tv-design-review.md).

Both packages are original and self-contained, with no scripts, MCP dependency, private inputs, model settings or automatic delegation. Each includes its license and attribution. The [license notice](../LICENSE-NOTICE.md) covers original skill text, reference notes and interface metadata under CC BY 4.0.

## 已有能力的复用边界

2026-10-26 的定向盘点核对了以下技能入口与部分许可文件；没有逐条审计所有附属资料，也没有运行它们。版本只说明本次看到的安装包，不代表最新版本、完整兼容性或效果认证。

| 能力 | 所见入口 / 版本 | 复用方式与限制 |
| --- | --- | --- |
| Web 视觉方向与风格 | Taste 插件 `2.0.0`：`design-taste-frontend`、风格专用技能 | 主入口明确偏向落地页、作品集与改版，并排除 dashboard、数据表格和多步骤产品 UI；不能作为所有界面的统一规则。所读包级与 taste 组件许可为 MIT，但本仓库未复制内容；将来引入时仍需逐项核对组件来源与署名 |
| Web 界面工程 | 同包 `frontend-ui-engineering` | 可用于 Web 组件、交互和响应式实现；与审阅方法互补，不等于原生平台实现能力 |
| Figma 操作与交接 | Figma 插件 `16.0.0`：`figma-use`、`figma-generate-library`、`figma-design-to-code`、`figma-swiftui` 等 | 保持由对应插件提供实际操作流程；账号访问、可用工具与当前版本另行核对。未建立这些技能文件可独立再分发的许可依据，不镜像 |
| Apple 实现与窗口适配 | `swiftui-specialist`、`swiftui-whats-new-27`、`app-resizability` | 仅在目标 SDK、系统与任务适用时读取；实现迁移入口不等于只读设计审查。未核定导出文件的再分发许可，不收入本仓库 |
| 运行验证 | `device-interaction` | 可作为目标环境提供的验收能力；其操作、委派和独占会话前提须按实际宿主另行确认，不成为本仓库通用要求 |
| 字体准备 | `font-fetch` | 属于本机工具适配；可找到字体不等于有权分发，机器路径和私有配置不进入公共技能 |

这份索引用于选择已有能力，不会自动调用、安装或升级它们，也不表示所有客户端都有同名技能。产品专用流程中的私人引用不作为公共技能的隐含依赖。

**Reuse limits** — The 2026-10-26 inventory covered entry points and selected licenses only. It did not run these tools, audit all files or establish current versions, compatibility or effectiveness.

- The main `design-taste-frontend` entry in Taste `2.0.0` targets landing pages, portfolios and redesigns. It excludes dashboards, data tables and multistep product UI. `frontend-ui-engineering` covers Web implementation. The package and Taste licenses inspected were MIT. No files were copied, and any future reuse still needs file-level checks.
- Figma `16.0.0` and the Apple tools listed above retain their own workflows, access and SDK conditions. Redistribution rights for exported files were not established. No copies are bundled.
- For `device-interaction`, the host determines which operations are permitted and whether delegation or an exclusive session is required. These conditions need separate confirmation. `font-fetch` can locate fonts but grants no distribution rights. The index invokes, installs and updates nothing.

## 接入、更新与回退

按 [OpenAI 官方技能说明](https://learn.chatgpt.com/docs/build-skills)，技能以 `SKILL.md` 为入口，可附带界面元数据；Codex 的项目发现目录是 `.agents/skills`。本仓库的普通 `skills/` 目录仅供创作，**本次未安装、注册或启用**。其余客户端的发现路径与元数据支持需分别核验，不能据文件格式宣称已经兼容。

获准试用时，先确认许可与项目采用范围，固定完整提交 SHA，只选所需技能并保留目标已有规则；复制完整技能文件夹到目标客户端认可的位置前，检查同名项并备份，不能覆盖或累积同名技能。先测试明确调用，再用有代表性的自然请求检查是否误触发；读取成功与行为有效分开验收。跨用户分发若需插件包装，另立明确任务，不在此处加入安装器或连接器。

更新时人工比较固定版本的内容与触发描述，重新检查 [边界案例](review-cases.md)。回退只恢复获准修改的技能目录/注册项及原引用，不改变账号、模型、记忆或项目代码；已经产生的产品改动另按项目恢复方案处理。没有自动更新任务。

**Integration scope** — The [OpenAI guide](https://learn.chatgpt.com/docs/build-skills) cited here distinguishes a skill entry point and optional interface metadata. This repository’s `skills/` is for authoring. The Codex discovery location in the cited guidance is `.agents/skills`. No skill was installed, registered or enabled by this work. Other clients remain unverified. The Chinese procedure above covers authorized trials at a pinned commit, backup, explicit and natural requests, [boundary cases](review-cases.md) and rollback. Restoring skill references cannot undo separate product edits. There is no automatic updater.

## 还缺什么

- **实际行为评估**：原轮只有作者的合成案例走查；后续定向证据见上面的本轮记录。自动选择、跨客户端加载、真实项目的前后效果对照仍未验证。优先用获准的 Web 与原生代表性任务评估，而非增加技能数量；合成样例和独立文档复核不能替代这些证据。
- **针对性无障碍验收**：正文已有检查边界，但没有完整 WCAG 审计器或原生辅助技术运行证据；正式符合性声明不能由这两个技能替代。
- **Token 与组件交接验证**：正文已有方法，尚无针对真实导出格式、变量绑定和代码组件映射的自动检查；需先获得具体输入与范围，再判断是否值得单独做技能。
- **许可与分发**：本版本原创技能内容采用 CC BY 4.0；技能效果的独立复核与正式发行仍未完成。第三方资产包、字体包或 SDK 文件不在许可范围内，也未随包提供。

本轮不创建这些未验证能力的空壳技能，不改旧项目和已安装技能。

**Evidence gaps** — The original walkthrough and later scoped reviews leave automatic selection, cross-client loading and project outcomes unverified. These skills supply no complete WCAG audit, native assistive-technology results or automated checks of real token exports, bindings and code mappings. Independent evidence of effectiveness and formal release remain pending. External assets, fonts and SDK files are outside the package license and distribution.

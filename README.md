# Design Standards

[English](README.en.md) · [项目管理](PROJECT_MANAGEMENT.md) · [任务](https://github.com/kairyo/design-standards/issues) · [PR](https://github.com/kairyo/design-standards/pulls)

项目介绍、使用指南、修订与来源说明、发布说明及 GitHub 协作采用中英双语。十章规范、Agent 专项要求、操作步骤和验收判据只维护一份中文权威正文。双语导读通过编号或链接指向同一条款。翻译不扩大声明或授权。现有材料按 [Issue #31](https://github.com/kairyo/design-standards/issues/31) 分批调整。

跨项目、跨平台的设计方法与验收指南。目标是让设计决定有依据、实现可追溯、质量可验证，而不是让所有产品长得一样。

**版本：v0.1 / `0.1.0-draft.3`。状态：REVIEW_CANDIDATE。2026-11-17 核对：[Issue #7](https://github.com/kairyo/design-standards/issues/7) 已按“规范复核与执行一致性”的限定范围结项，[总议题 #1](https://github.com/kairyo/design-standards/issues/1) 仍开放，正式发布仍待决定。首轮全库独立内容复核及后续增补保留各自版本与证据，不合并为当前全库认证；实际项目验收由采用项目负责。当前待办与历史限制分别见[状态摘要](REVIEW.md)和[复核范围与记录归属](reviews/2026-11-17-review-scope.md)。**

此前自适应保真与回归条款已完成限定范围的独立文档复核，两项发现已修订并复核。2026-11-17 新增的导航、材质与原型条款已完成首轮独立文档复核，三项意见已修订并通过定向独立复核；见[审阅记录](REVIEW.md)。对应示例的八项与十二项执行栏仍为 NOT_RUN；单独试点的限定证据另记，不回填示例或自动转为本库的结项前提。

适用于 Web/HTML、Apple 原生客户端和 Android 的设计规划、交接与验收。框架、操作系统、字体和渲染方式不同，不能保证一套数值或一个工具流程直接适用所有项目。本仓库不是平台官方规范，也不是“安装即提高审美”的技能包。

## 从哪里开始

| 工作 | 入口 |
| --- | --- |
| 明确设计目标、层级与品牌 | [01 原则](docs/01-principles.md)、[02 探索](docs/02-exploration.md) |
| 组织 Figma、准备实现输入 | [03 Figma 与交接](docs/03-figma-handoff.md)、[导回后的可编辑性交接](templates/figma-editable-handoff.md) |
| 建立可复用视觉语言 | [04 设计系统](docs/04-design-systems.md) |
| 处理系统与窗口差异 | [05 Apple](docs/05-apple.md)、[macOS 桌面控件](docs/05-apple.md#macos-桌面控件)、[06 Android](docs/06-android.md) |
| 设计电视应用，排查遥控器、焦点与播放 | [Apple TV（tvOS）](docs/05-apple.md#tvos)、[Android TV](docs/06-android.md#android-tv)、[电视设计与排查附页](templates/tv-design-review.md) |
| 本地化、主题与无障碍 | [07 包容性设计](docs/07-inclusive-design.md) |
| 从设计到真实运行验收 | [08 实现与验收](docs/08-implementation-acceptance.md)、[从代码线索复核 Duo 导航](docs/08-implementation-acceptance.md#从代码线索复核-duo-导航) |
| 判断资料是否可信、是否适用 | [09 来源与经验](docs/09-reference-library.md)、[来源登记](references/sources.md) |
| 项目采用、例外、更新与退出 | [10 采用与维护](docs/10-adoption-maintenance.md) |
| 用技能执行设计方向或自适应审阅 | [技能目录与复用边界](skills/README.md)、[边界案例](skills/review-cases.md) |

可直接讨论的材料：[设计 brief](templates/design-brief.md)、[采用记录](templates/adoption-record.md)、[验收记录](templates/verification-record.md)、[匿名合成案例](examples/anonymous-cases.md)、[表单提交与纠错完整示例](examples/form-submit-recovery.md)、[分步表单往返示例](examples/stepped-form-branch-return.md)。完整示例串联 02、04、07、08 章，分步示例补充草稿、有效数据和焦点的往返检查；示例执行栏保留 NOT_RUN，仓库外历史演示的限定结果另见[表单记录](reviews/2026-11-06-form-validation.md)，不表示本仓库已有可运行表单。

`skills/` 内新增两个自包含的原创审阅技能；它们仍是候选，没有全局安装、自动注册或启用到现有项目。已有第三方设计插件只作能力索引，不随本仓库分发。

专项补充：[Figma 变量绑定与主题切换示例](examples/figma-variable-theme.md)、[落地页 brief 可选附页](templates/landing-page-brief.md)。前者串联 03、04、08 章的样本、消费者、模式与恢复；后者补充 02 章的来访入口、主要动作和主张证据。两者均为原创方法与合成内容；变量示例自身的执行栏保持 NOT_RUN，单独阅读试点的 Figma 样本不替代该记录，落地页效果仍未验证。

[自适应保真与回归合成案例](examples/adaptive-fidelity-regression.md)连接原稿版本、图片用途与比例、滚动提示、相邻布局和状态保留，并复用验收模板记录覆盖矩阵。八项产品检查均为 `NOT_RUN`，不规定设备尺寸、卡片比例、露出量或分栏数量。

[自适应导航、材质与原型合成案例](examples/adaptive-navigation-materials.md)补充控件语义、嵌套材质、实际点击区域、目标与返回状态、背景/前景职责及工具恢复。十二项执行检查均为 `NOT_RUN`；结构全量扫描、画面样本和实际路径分别记覆盖范围，不以项目参数或工具成功代替通用方法和产品验收。

视觉方法补充：[视觉方向记录](templates/visual-direction-record.md)、[历史验证与本次整合](reviews/2026-11-06-visual-craft.md)。选择性吸收固定来源的排版、产品层级与局部润色方法；合成样例的浏览器结果与人的偏好/理解效果分开，技能仍未安装。

## 四种声明，不混在一起

- `OFFICIAL_REQUIREMENT`：有明确出处与适用条件的官方规范性要求；不是所有官方建议都属于此类。
- `TEAM_RECOMMENDATION`：本仓库提出的方法，包括对官方设计建议的选择性采用；不是官方背书。
- `PROJECT_CHOICE`：由具体项目决定的品牌、语言、范围、数值、技术栈与流程。
- `UNVERIFIED`：尚未读到有效来源或尚无对应验证证据；不能拿来签署通过。

“来源已读取”“建议值得采用”“项目已批准”“实现已验收”分别记录。正文默认是 `TEAM_RECOMMENDATION`，其他分类在相应段落明确标注。

## 边界

本仓库不改变任何现有项目的设计、规则或权限。采用需由项目明确选择章节并固定完整 commit SHA，处理冲突后再执行；不能因为本仓库更新就自动覆盖冻结设计。

本仓库不统一模型、账号、权限、记忆、个人设置、工程流水线或数据库规则，也不新增发布授权。具体工作仍遵守当前项目的管理与安全要求。

这里只存原创方法、公开资料的链接及简短适用说明。没有私有项目标识、真实用户资料、设计文件、字体、图标包、第三方文档镜像或 SDK 导出文件。

## 维护与状态

- [规范复核、执行偏差与项目验收](reviews/2026-11-17-review-scope.md)
- [GitHub 项目管理与双语约定](PROJECT_MANAGEMENT.md)
- [项目总议题](https://github.com/kairyo/design-standards/issues/1)、[里程碑](https://github.com/kairyo/design-standards/milestones)
- [协作整理验证记录](reviews/2026-11-03-github-management.md)
- [变量示例与落地页附页验证记录](reviews/2026-11-05-figma-landing.md)
- [表单纠错与验收判据验证记录](reviews/2026-11-06-form-validation.md)
- [全库独立内容复核](reviews/2026-11-04-repository-review.md)、[最小文字案例包](reviews/text-cases/README.md)
- [贡献与公开检查](CONTRIBUTING.md)
- [本仓库 Agent 维护入口](AGENTS.md)
- [变更记录](CHANGELOG.md)
- [审阅记录与未完成项](REVIEW.md)
- [许可范围与署名](LICENSE-NOTICE.md)、[第三方资料声明](THIRD-PARTY-NOTICES.md)

本版本的原创文档、模板、示例和技能文本采用 [CC BY 4.0](LICENSE)，原创检查代码采用 [MIT](tools/LICENSE)；具体文件范围、署名方式与第三方例外见许可说明。贡献者按对应许可提供有权提交的内容。许可授予与质量验收分别记录；本审阅稿不宣称已被任何生产项目采用。

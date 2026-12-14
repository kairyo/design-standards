# 变更记录

## 未发布 · 图标按钮与可见标签 / Unreleased · Icon buttons and visible labels

2026-12-01，视觉方向审阅技能候选版更新至 `0.1.0-draft.4`。新增[合成阅读列表示例](skills/design-direction-review/references/visual-craft.md#什么时候可以用图标替代文字)，用开始与继续阅读两个动作讨论何时保留可见标签，并记录键盘提示及大字布局的取舍。示例引用 2026-11-06 的浏览器实验，首次使用者能否认出动作、真实触屏及读屏表现仍待验证。

On 2026-12-01, the visual direction review skill candidate moves to `0.1.0-draft.4`. A [synthetic reading-list case](skills/design-direction-review/references/visual-craft.md#什么时候可以用图标替代文字) compares starting and resuming an article to show when to keep a visible label. It records trade-offs in keyboard hints and large-text layouts from the 2026-11-06 browser experiment. First-use recognition, physical touch input and screen-reader behavior remain untested.

## 未发布 — 电视遥控焦点审阅 / Unreleased TV remote focus review

2026-11-25，[自适应审阅技能](skills/adaptive-ui-review/SKILL.md)更新至 `0.1.0-draft.3`，补充远距安全区、遥控器方向焦点、确认与返回，以及列表刷新后的焦点恢复。新增一对[技能选择案例](skills/review-cases.md)。[来源登记 S27–S37](references/sources.md#s27)逐条标明读取日期、范围状态和许可入口，并分别注明 Apple 原页可见的变更标记和 Android 原页的 UTC 更新日期。

On 2026-11-25, the [adaptive review skill](skills/adaptive-ui-review/SKILL.md) moves to `0.1.0-draft.3` and adds safe areas at viewing distance, directional remote focus, activation, Back and focus recovery after list updates. Two [skill selection cases](skills/review-cases.md) cover the scope boundary. Each [source entry S27–S37](references/sources.md#s27) now carries its reading date, scoped-read status and licensing reference. Published Apple change markers and Android page update dates in UTC are identified separately.

## 未发布 · 双语使用与来源说明 / Unreleased · Bilingual usage and source notes

2026-12-14，[Issue #31](https://github.com/kairyo/design-standards/issues/31) 第二批补齐 7 份模板、6 份示例、[技能目录](skills/README.md)、[边界案例](skills/review-cases.md)和两份包内参考页的中英文导读。[来源索引](references/sources.md#按用途查找--find-a-source-by-task)按用途串联 S01–S40、许可边界和对应正文。保留原读取记录及 S33/S34 左右定位键分歧的 `UNVERIFIED` 状态。中文执行条款、技能触发描述和历史结果未改。

On 2026-12-14, phase 2 of [Issue #31](https://github.com/kairyo/design-standards/issues/31) adds bilingual guidance to 7 templates, 6 examples, the [skills directory](skills/README.md), [boundary cases](skills/review-cases.md) and two package reference pages. The [source index](references/sources.md#按用途查找--find-a-source-by-task) groups S01–S40 by use and links them to license limits and the relevant guidance. Original reading records are preserved. The S33/S34 conflict over left and right seeking remains `UNVERIFIED`. Chinese procedures, skill descriptions and historical results are unchanged.

## 未发布 · 维护与评分规则 / Unreleased · Maintenance and grading rules

2026-12-13，[Issue #31](https://github.com/kairyo/design-standards/issues/31) 第一批统一了语言分工。[维护指令](AGENTS.md)和[复跑步骤](reviews/text-cases/README.md#复跑步骤)各保留一份中文正文。六道题的 4 条评级定义、3 条失败条件和 18 条必要判断改用中文。[首轮记录](reviews/text-cases/2026-11-04-run.md)仍引用当时的英文判据。检查器核对题号、数量、归档链接和本库以 `#` 开头的 Markdown 标题锚点。新增回归测试覆盖中英混排、数字、连字符和同名标题。题面、历史成绩与项目验收条件不变。

On 2026-12-13, phase 1 of [Issue #31](https://github.com/kairyo/design-standards/issues/31) clarified the language policy. The [maintenance instructions](AGENTS.md) and [rerun procedure](reviews/text-cases/README.md#复跑步骤) each have one authoritative Chinese text. The six cases now use Chinese for all 4 rating definitions, 3 failure conditions and 18 required judgments. The [first run](reviews/text-cases/2026-11-04-run.md) links to its original English rubric. The checker verifies case IDs, counts, archived links and local anchors for Markdown headings marked with `#`. New regression tests cover mixed Chinese and English, numbers, hyphens and repeated headings. Prompts, historical scores and project acceptance criteria are unchanged.

## 未发布 · macOS 查阅入口与 Duo 导航案例 / Unreleased · macOS references and Duo navigation case

2026-12-02，第 05 章增加菜单栏、窗口、快捷键和设置四个 [macOS 查阅入口](docs/05-apple.md#macos-桌面控件)。第 08 章用[展览清单案例](docs/08-implementation-acceptance.md#从代码线索复核-duo-导航)区分代码线索、当前窗口中的导航、目的地和返回落点。[视觉方向附页](templates/visual-direction-record.md)新增可选的图形识别提问。产品操作和参与者识别测试均为 `NOT_RUN`。[Issue #29](https://github.com/kairyo/design-standards/issues/29) · [验证记录](reviews/2026-12-02-apple-review.md)

On 2026-12-02, chapter 05 adds four [macOS references](docs/05-apple.md#macos-桌面控件) for the menu bar, windows, shortcuts and settings. Chapter 08 uses a [synthetic exhibition list](docs/08-implementation-acceptance.md#从代码线索复核-duo-导航) to distinguish a source match, the navigation displayed in the current window, its destination and the return path. The [visual worksheet](templates/visual-direction-record.md) adds an optional graphic-recognition question. Product actions and recognition tests with participants are `NOT_RUN`. [Issue #29](https://github.com/kairyo/design-standards/issues/29) · [Verification record](reviews/2026-12-02-apple-review.md)

## 未发布 · 可编辑性交接与按路径验收 / Unreleased · Editable handoff and entry-path checks

2026-12-01，第 03 章新增[导回 Figma 后的交接模板](templates/figma-editable-handoff.md)，由第二位编辑者改长中文、切换按钮状态、缩窄画板，并核对实例和变量绑定。第 08 章按实际进入路径检查同一长标题。第 04 章分别检查可离线进入的楼层图和展区的实时状态。三项均为按需采用的合成例，Figma 和产品操作保留 `NOT_RUN`。[Issue #27](https://github.com/kairyo/design-standards/issues/27)

On 2026-12-01, chapter 03 adds a [Figma handoff worksheet for reimported designs](templates/figma-editable-handoff.md). A second editor lengthens Chinese text, switches a button state, narrows the frame and checks instance and variable bindings. Chapter 08 checks the same long title via its actual entry paths. Chapter 04 checks access to an offline floor map separately from the exhibit’s live status. All three are conditional synthetic examples. Figma and product actions remain `NOT_RUN`. [Issue #27](https://github.com/kairyo/design-standards/issues/27)

## 未发布 — Apple TV 与 Android TV 设计及验收 / Unreleased Apple TV and Android TV design and verification

2026-11-25，05、06 章新增两端各自的远距布局、遥控焦点、返回、账户、媒体及商店交付条件。07、08 章补充辅助操作与代表流程的证据要求。[电视设计与排查附页](templates/tv-design-review.md)提供设计交接字段及十二项按功能选用的排查动作。补读 S01、S03 并登记 S27–S37。Android 官方资料对左右定位键的描述有分歧，登记为待核实。合成例保留待执行状态，实际产品和商店结果由采用项目记录。

On 2026-11-25, chapters 05 and 06 add platform-specific guidance for viewing distance, remote focus, Back, accounts, media and store submissions. Chapters 07 and 08 cover accessibility and evidence for a representative flow. The [TV worksheet](templates/tv-design-review.md) adds design handoff fields and twelve checks to select by feature. S01 and S03 were revisited and S27–S37 added. The two Android sources disagree on left/right seeking, which remains unverified. The synthetic example awaits execution. Adopting projects record their own device and store results.

## 未发布 — 视觉技能草案提交整合 / Unreleased visual-skill draft submission integration

2026-11-17，基于主线 `881ef4a81b1226e48a3be1194f0ebc62ac5fb4b7` 整合 2026-11-06 的视觉方法草案，准备提交、推送功能分支并创建中英双语 PR；不合并、不启用自动合并，不安装技能或改变采用项目。保留主线新增内容和本地原草案。原草案的 Impeccable S24、Interface Design S25 分别调整为 S25、S26，现有 Apple 材质 S24 原样保留；下方旧条目的编号保留其历史含义。仓库版本保持 `0.1.0-draft.3`，仅 `design-direction-review` 元数据从 `0.1.0-draft.2` 升为 `0.1.0-draft.3`，`adaptive-ui-review` 仍为 `0.1.0-draft.2`。验证范围与整合记录见[视觉方法复核](reviews/2026-11-06-visual-craft.md)。

On 2026-11-17, integrate the 2026-11-06 visual-method draft onto main `881ef4a81b1226e48a3be1194f0ebc62ac5fb4b7` for a feature-branch commit, push, and bilingual PR. Do not merge, enable auto-merge, install skills, or change adopting projects. Preserve later main content and the original local draft. Renumber draft Impeccable S24 and Interface Design S25 to S25 and S26; retain the existing Apple materials S24 unchanged. Earlier entries keep their historical numbering. Repository version remains `0.1.0-draft.3`; only `design-direction-review` metadata moves from `0.1.0-draft.2` to `0.1.0-draft.3`, while `adaptive-ui-review` stays at `0.1.0-draft.2`. See the [visual-method review](reviews/2026-11-06-visual-craft.md) for verification scope and integration records.

## 未发布 — 状态入口提交整理 / Unreleased status entry-point submission preparation

2026-11-17，维护者授权提交、推送状态入口整理，创建中英双语 PR，并按草稿更新 Issue #1；保留 #1 开放，不合并或启用自动合并。在 REVIEW 补充本地独立复核的范围、已解决发现和已审差异标识，并明确下方本地阶段的“未提交”等文字是历史快照。实际提交与 PR 结果由关联台账记录。四文件范围、规范条款、原始结果、版本与许可不变；没有新增产品验收。

On 2026-11-17, the maintainer authorized committing and pushing the entry-point cleanup, creating a bilingual PR, and updating Issue #1 from its draft. Keep #1 open; do not merge or enable auto-merge. REVIEW adds the local independent-review scope, resolved findings, and reviewed-diff identifier, and identifies earlier uncommitted wording as historical local-stage snapshots. The linked register records actual commit and PR outcomes. The four-file scope, standards clauses, original results, versions, and licenses remain unchanged; no product acceptance is added.

## 未发布 — 当前状态入口整理 / Unreleased current-state entry-point cleanup

2026-11-17，基于主线 `04a59c89ac63d7fbb35d346d10dfefb1b1890af0`，同步两个 README 的 #7 已结项、#1 仍开放及正式发布待决定状态；在 [REVIEW](REVIEW.md) 增加当前状态摘要，将本库维护待办、维护者决定、历史证据限制和采用环境检查分开。旧“待决定 / 未验证”清单折叠保留，原文与原始结果不改。

本轮只在本地整理四个状态入口文件，并另行准备 Issue #1 的中英双语更新稿；未提交、推送或更新 GitHub。十章正文、模板、示例、技能内容及元数据、版本和许可保持原样，没有重跑案例或继续演示验收。总议题的结项条件与正式发布决定不在本轮改变。

On 2026-11-17, use main `04a59c89ac63d7fbb35d346d10dfefb1b1890af0` to align both READMEs with #7's closure, #1's open status, and the pending formal-release decision. Add a current status summary to [REVIEW](REVIEW.md), separating repository maintenance tasks, maintainer decisions, historical evidence limits, and adoption-environment checks. Fold the former pending/unverified list while preserving its original text and results.

This round changes four status entry-point files locally and prepares a separate bilingual Issue #1 draft, without committing, pushing, or updating GitHub. All ten chapters, templates, examples, skill content and metadata, versions, and licenses remain unchanged. No cases were rerun or demo acceptance continued. This round changes neither the tracking issue's closure criteria nor the formal-release decision.

以下条目保留各自阶段的事实与授权。“未发布”表示尚未正式发行，不等于内容尚未合入 main；“未提交”“待审”等文字不能单独用于判断后续状态。当前状态见上方关联的 REVIEW 摘要；历史证据不因此升级为新的通过结论。

Entries below retain the facts and authorization of their respective stages. “Unreleased” means not formally released, not necessarily absent from main. Wording such as uncommitted or awaiting review cannot alone establish later status. See the linked REVIEW summary for current state; historical evidence does not thereby become a new pass result.

## 未发布 — 复核范围与验证记录归属 / Unreleased review scope and evidence ownership

2026-11-17，新增规范问题、执行偏差与实际项目验收的双语索引，整理 Issue #7 的完成条件及阅读合成试点六项发现的归属；同步双语入口、验收模板的用途说明及历史记录导航。历史正文、原始结果、十章规范、示例执行栏、版本与许可保持原样；检查器只增加新索引的文件清单项。

本轮仅本地整理，并在仓库外准备 Issue #7 的双语更新稿；未提交、推送或更新 GitHub，没有继续修演示、重跑案例或开启读屏。两项读屏继续暂缓，失败不因重新归类变为通过；规范复核结项与实际项目验收、正式发布分别决定。

On 2026-11-17, add a bilingual index distinguishing standards issues, execution deviations, and consumer-project acceptance, including proposed Issue #7 completion criteria and classification of six synthetic reading-pilot findings. Align bilingual entry points, the verification template's usage note, and navigation from historical records. Historical bodies/results, all ten chapters, example execution fields, version, and licenses remain intact; the checker only gains the new index in its file inventory.

This round is local only, with a bilingual Issue #7 draft prepared outside the repository. No commit, push, or GitHub update occurred; no further demo repairs, case reruns, or screen-reader checks were performed. The two screen-reader checks remain deferred; reclassification does not turn failures into passes. Standards-review closure, consumer-project acceptance, and formal release remain separate decisions.

## 未发布 — PR #17 验证记录与提交整理 / Unreleased PR #17 evidence and submission preparation

2026-11-17，维护者授权将已修订内容与验证记录提交、推送到原功能分支并更新双语 PR 说明；新增公开验证记录与预期文件清单，核心三项条款不再修改。下方本地阶段的未提交与待审说明保留为各自时点的快照。本次不合并、不启用自动合并，主线与固定采用版本保持不变。

On 2026-11-17, the maintainer authorized committing and pushing the corrections and verification records to the original feature branch, and updating the bilingual PR description. Add a public verification record and its expected-file entry without changing the three reviewed rules. Earlier local-stage statements about uncommitted work and pending review remain snapshots of their respective times. Do not merge or enable auto-merge; main and pinned adoption remain unchanged.

## 未发布 — PR #17 复核意见修订 / Unreleased PR #17 review corrections

2026-11-17，针对固定提交 `6ed3ec1b790348643d16f5e242017a354576b5f2` 的一项 P2 与两项 P3 复核意见，仅在本地修订：

- 05 章补回 Apple 工具栏纯文本项的例外，并同步 S02 的定向核对记录及 N02 反例。
- N06 将同一动作的命中一致性限定在同一语义操作内，保留复合控件的独立子操作；N09 明确模拟结果不能替代真实后台证据。
- 同步双语审阅状态：首轮独立文档复核已完成，三项修订经定向独立复核确认解决；下方此前候选段落中的待审状态为当时快照，原文保留。N01–N12 仍全部为 NOT_RUN；没有执行产品或后台验收，当前固定采用版本保持不变。本轮未提交、推送、合并或开启自动合并。

On 2026-11-17, address one P2 finding and two P3 suggestions from the review of fixed commit `6ed3ec1b790348643d16f5e242017a354576b5f2` in local changes only:

- Restore the text-only toolbar-item exception in chapter 05, with the scoped S02 recheck and N02 counterexample aligned.
- Limit N06 hit-region consistency to one semantic operation while preserving independent child actions in composite controls. Clarify in N09 that simulated outcomes do not establish real backend behavior.
- Align bilingual review status: the first independent document review is complete, and targeted independent review confirmed that the three corrections resolve their respective items. Pending-review statements in the earlier candidate entry below are snapshots of that time and remain unchanged. All N01–N12 remain NOT_RUN; no product or backend acceptance was performed, and pinned adoption is unchanged. No commit, push, merge, or auto-merge was performed in this round.

## 未发布 — 自适应导航、材质与原型 / Unreleased adaptive navigation, materials, and prototypes

2026-11-17，基于当前固定版本增加通用方法；版本号、许可、候选状态及既有验收结论不变。

- 03、04、05、08 章补充控件迁移前的语义映射、嵌套材质与主题绑定、实际热区与目标语义、背景延展及受限主题素材、变量/组件迁移和可恢复的工具执行。
- 扩展现有验收模板，新增无真实项目标识或参数的合成案例；十二项执行检查均为 NOT_RUN。结构、画面与实际路径分别记录范围，作者检查与独立审阅分开。
- 定向补读 Apple 导航来源 S02，新增材质来源 S24；没有重新认证其余来源或平台 API。同步双语入口与来源/文件清单，检查器其余逻辑不变。
- 本轮形成文档候选后，维护者授权提交到 GitHub 并建立专门 Issue/PR，交主管复核，明确不合并。独立审阅仍待完成；正式发布与消费项目采用不在本次范围。

On 2026-11-17, add general methods based on the current pinned version. The version number, licenses, candidate status, and existing verification conclusions remain unchanged.

- Extend chapters 03, 04, 05, and 08 with semantic mapping before control migration, nested materials and theme bindings, actual hit regions and destination semantics, background extension and constrained theme assets, variable/component migration, and recoverable tool execution.
- Extend the existing verification template and add a synthetic example without real project identifiers or parameters. All twelve execution checks remain NOT_RUN. Structural, visual, and exercised-path coverage are recorded separately, as are author checks and independent review.
- Re-read the scoped Apple navigation guidance in S02 and add material source S24, without recertifying other sources or platform APIs. Align bilingual entry points and source/file inventories; other checker logic is unchanged.
- After the documentation candidate was prepared, the maintainer authorized submission to GitHub with a dedicated issue/PR for supervisor review, explicitly without merging. Independent review remains pending; formal release and consumer adoption are outside this scope.

## 未发布 — 自适应保真与回归验收 / Unreleased adaptive fidelity and regression verification

2026-11-09，新增通用方法与原创合成案例；版本号、许可和 `REVIEW_CANDIDATE` 状态不变。

- 03 章补充原稿差异与已批准修正的保护、父容器/图片/文字几何读回和字体引用保护；沿用既有二维画布整理方法。
- 04 章区分图片用途、素材/容器/显示比例与裁剪，补充横向内容的发现和到达；05 章细化功能保留、内容分栏和控件/安全区域的分别核验。
- 08 章与现有验收模板补充适配矩阵、相邻影响联合复验及问题来源证据；新增不含项目资料或具体尺寸的合成案例，八项产品检查仍为 `NOT_RUN`。
- 同步双语入口、审阅状态与检查器文件清单；未增加外部来源或官方要求，未修改技能、消费项目采用记录或现有设计。作者检查与独立审阅分别记录于 REVIEW，未执行产品或真机验证。

On 2026-11-09, add general methods and an original synthetic example. Version, licenses, and `REVIEW_CANDIDATE` status remain unchanged.

- Extend chapter 03 with source-delta and approved-fix preservation, parent/image/text geometry readback, and font-reference protection; retain the existing two-dimensional canvas organization method.
- Distinguish image roles, source/container/display proportions, and cropping in chapter 04, including discovery of and access to horizontal content. Clarify feature preservation, content-based columns, and separate control/safe-area checks in chapter 05.
- Extend chapter 08 and the existing verification template with an adaptation matrix, joint checks of adjacent effects, and evidence for issue origin. Add a synthetic example without project material or concrete dimensions; all eight product checks remain `NOT_RUN`.
- Align bilingual entry points, review status, and the checker inventory. Add no external sources or official requirements, and change no skills, consumer adoption records, or existing designs. Record author checks and independent review separately in REVIEW; no product or physical-device validation was performed.

2026-11-10，整合主线表单纠错增补，保留双方内容；按独立初审补清问题归因所需的修复前后目标证据，以及 A08 的加载与失败恢复动作。验证与复核范围见 REVIEW，八项产品检查仍为 `NOT_RUN`。

On 2026-11-10, integrate the main-branch form-correction additions while preserving both sets of guidance. Following independent initial review, clarify the before/after target evidence needed for attribution and A08's loading and failure-recovery actions. See REVIEW for validation and review scope; all eight product checks remain `NOT_RUN`.

## 未发布 — 视觉细化与方向记录 / Unreleased visual craft and direction records

2026-11-06，本地候选，仓库版本与发布状态不变。

- 补强设计方向审阅技能，新增按需参考；单个技能候选元数据更新至 `0.1.0-draft.3`，保留已有范围与设计权威来源。
- 增加视觉方向可选记录，由主 brief、02 章与双语 README 接入；登记固定来源 S24–S25 和采用/舍弃边界，不引入第三方技能或素材。
- 增加[双语验证记录](reviews/2026-11-06-visual-craft.md)，区分合成 CSS 样例、作者文字推演、人的效果证据和独立复核。已有读屏暂缓安排不变；更新检查器文件清单与五个精确 GitHub 来源路径。

On 2026-11-06, prepare a local candidate without changing the repository version or release status.

- Extend the design-direction review skill with optional supporting guidance; advance that skill's candidate metadata to `0.1.0-draft.3` while preserving scope and design authority.
- Add an optional visual-direction record linked from the main brief, chapter 02, and both READMEs; register pinned S24–S25 and selective-adoption boundaries without importing skills or assets.
- Add a bilingual verification record separating the synthetic CSS specimen, author text walkthroughs, human-effectiveness evidence, and independent review. Preserve screen-reader deferral; update the checker inventory and five exact GitHub source paths.

## 未发布 — 表单纠错与验收判据 / Unreleased form correction and acceptance criteria

2026-11-06，补充三条团队检查建议；版本、来源与发布状态不变。

- 第 07 章区分仅回看字段、实际编辑与重新提交；已确认的错误不因焦点切换而自行消失。
- 第 08 章增加纠正后第一次提交的连续操作检查，分别记录指针、键盘、请求与业务结果，不限定固定高度等实现。
- 验收模板要求拆分组合检查的子项并保留未完成条件；暂缓安排与验收结论分开，历史记录不改写为通过。这些文字增补不新增产品或读屏测试通过结论。
- 增加[双语验证记录](reviews/2026-11-06-form-validation.md)并同步两个 README 入口与检查器清单；分开历史合成演示、当前文字复核和按需恢复的读屏暂缓安排。

On 2026-11-06, add three team-level checking recommendations; version, sources, and release status remain unchanged.

- Chapter 07 distinguishes revisiting a field, editing it, and resubmitting; confirmed errors do not disappear solely because focus changes.
- Chapter 08 adds a continuous-action check of the first submission after correction, recording pointer and keyboard paths, requests, and business results separately without prescribing fixed-height layouts or another implementation.
- The verification template separates composite checks into subchecks and retains outstanding conditions. Deferral is distinct from acceptance, and historical records are not rewritten as passes. These text additions establish no new product or screen-reader test passes.
- Add a bilingual verification record and align both README entry points and the checker inventory; distinguish the historical synthetic demo, current document review, and deferred screen-reader checks that resume only when requested.

## 未发布 — 全库复核后续 / Unreleased repository-review follow-ups

2026-11-05 入库整理：以已合并 PR #12 的 main 为基线，保留下面的原轮结果；题面与判据作为可选维护材料，原答和历史评分不作为当前组合的新验证。补记配置证据边界，未重跑历史案例。

Publication preparation on 2026-11-05 uses main after PR #12, preserving the original results below. Prompts and criteria are optional maintenance material; original responses and historical scores are not new validation of the combined candidate. Clarify configuration-evidence limits without rerunning historical cases.

- 保存对 `4102b2bf8ce2bd29a69c0cde5436aa8fba64f322` 的首轮全库独立内容复核及21条来源的实际核对范围；保留真实产品、技能加载与效果验证缺口。
- 限定历史报告的时点及技能 WCAG 来源说明的主语；第03章增加普通卡片、有意溢出与漂浮说明的合成短例，保留原保护边界。
- 增加题面、判据与运行记录分开的最小文字案例包及双语使用说明；同步入口和结构检查。版本号、许可和正式发布状态不变。

- Preserve the first repository-wide independent content review of `4102b2bf8ce2bd29a69c0cde5436aa8fba64f322` and actual checking scope for 21 sources; retain gaps in real-product, skill-loading, and effectiveness evidence.
- Date historical report statements and clarify the subject of the skill's WCAG source scope. Add a short synthetic chapter-03 example distinguishing ordinary cards, intentional overflow, and floating annotations while preserving protection boundaries.
- Add a minimal text-case suite with separate prompts, criteria, and run records plus bilingual instructions; align entry points and structural checks. Version, licenses, and formal-release state are unchanged.

## 未发布 — Figma 变量示例与落地页附页 / Unreleased Figma variable example and landing-page appendix

2026-11-05，新增两项设计文档补充，版本、许可与发布状态不变。

- 新增最小 Figma 变量/样式关联、基础样本、Light/Dark 往返、单变量传播与恢复示例；七项实操仍为 NOT_RUN，不替代代码主题或原有十八项产品验收。
- 新增落地页 brief 可选附页及合成填写示例，补充来访入口、主要动作、顾虑、主张证据和收敛条件；不覆盖批准设计或冒充转化效果验证。
- 连接 02、03、04、08 章与现有模板，同步双语入口、第三方归属和验证记录；新增固定版本方法参考 S22 与官方能力来源 S23。检查器仅扩展文件/来源清单及三个精确 GitHub 地址，没有安装或执行外部技能。

On 2026-11-05, add two design documentation supplements. Version, licenses, and release status are unchanged.

- Add a minimal example covering Figma variable/style associations, bound samples, Light/Dark round trips, propagation of a single-variable change, and restoration. Seven execution checks remain NOT_RUN; they do not replace code-theme checks or the existing eighteen product checks.
- Add an optional landing-page brief appendix and synthetic filled example covering visitor entry, the primary action, objections, claim evidence, and convergence. It neither overrides approved designs nor establishes conversion effectiveness.
- Connect chapters 02, 03, 04, and 08 with existing templates; align bilingual entry points, third-party attribution, and the verification record. Add pinned method reference S22 and official capability source S23. Extend only checker inventories and three exact GitHub URLs, without installing or executing external skills.

## 未发布 — 许可与贡献条件 / Unreleased licensing and contribution terms

2026-11-04，按维护者决定为包含本变更的版本明确许可范围；版本号及审阅候选状态保持不变。

- 原创文档、模板、示例和技能文本采用 CC BY 4.0；现有检查脚本采用 MIT。随附标准许可全文，并明确第三方例外、署名和修改说明。
- 两个技能包各自携带 CC BY 4.0 许可原文和署名，界面描述元数据一并明确归属；技能行为与描述保持不变。
- 同步双语 README、许可说明、贡献指南、第三方声明、项目说明与 PR 模板。贡献者保留版权，按对应许可提供有权提交的内容；历史许可待定记录保留。
- 检查器增加许可文件清单、已核对文本的完整性检查及两个精确许可/署名 URL；设计来源登记与原有检查边界保留。

On 2026-11-04, the maintainer's decision defines license scope for versions carrying this change. The version number and review-candidate status remain unchanged.

- Original documentation, templates, examples, and skill text use CC BY 4.0; the existing checker uses MIT. Include the standard full texts and define third-party exceptions, attribution, and modification notices.
- Each skill package carries the CC BY 4.0 text and attribution, with interface-description metadata explicitly covered; skill behavior and descriptions are unchanged.
- Align both READMEs, the bilingual license notice, contribution guide, third-party notices, project guidance, and PR template. Contributors retain copyright and submit authorized material under the applicable license; historical pending-license records are preserved.
- Extend the checker with the license-file inventory, integrity checks for reviewed texts, and two exact licensing/attribution URLs. Preserve the design-source registry and existing checking boundaries.

## 未发布 — 表单提交与纠错（功能分支审阅）

基于 `0.1.0-draft.3` 增补 02、04、07、08 章，版本号与正式发布状态不变。

- 02 章补充模式选择与代价；04 章补充 token 追踪及组件状态行为；07 章补充表单纠错操作检查；08 章补充问题影响、优先级、复验及自动结果的人工判断。
- 新增一个完整原创表单示例，串联 brief、模式取舍、状态转换、组件映射、无障碍动作和 12 项待执行验收；明确字段拒绝、可重试失败、不可重试整单拒绝、结果未知与成功的区别。
- 按案例验证发现的缺口补充 02、04、07 章及分步往返示例的 6 项待执行验收，区分草稿、有效字段、步骤完成与确认内容，并具体写出焦点保持/转移条件。验收模板与完整示例明确纠错重提后的实际业务结果核对；并发编辑恢复仍留待后续。
- 扩展现有设计 brief 与验收模板，保留原有示例及证据边界，不新增一套平行模板。
- 新增来源 S18–S21，补记 S12 的定向阅读范围和第三方归属；检查器增加两个表单示例、来源编号及两个固定 GitHub 文件入口，没有开放任意 GitHub 路径。案例修订是原创团队建议与合成项目选择，未增加外部来源或改变官方要求。
- 本地文档增补不包含产品实现、技能安装或消费项目升级；表单运行、读屏、服务查询和防重复效果均未验证。检查与独立文档复核记录见 REVIEW。
- 汇总两轮文字案例验证：保留首轮 12 例的历史结果；复测对原始旧版、修复前、修复后三个快照执行同一组 16 例，分别为 12、13、16 项完整通过，其余为部分通过，无失败项。REVIEW 记录逐案结果、题面调整、判读波动及原始材料未随库公开的边界；18 项产品检查仍未执行。

## 0.1.0-draft.3 — 2026-11-02

补充 Figma 画布边界与空间组织；仍为审阅候选，本轮独立复核与正式发布分开记录。

- 03 章区分官方近似坐标范围与团队排布建议，不把能力描述当作规范性要求、精确裁切线或推荐铺满目标。
- 补充 Page/Section 分组、完整外框与可见渲染外延、下一完整组预留、母组件来源和按用途增页的方法。
- 明确整理授权与节点/依赖保护、跨页核验、真实总览与局部证据，并区分自动化载荷限制和画布容量。
- 新增来源 S17，分别保留新旧来源的实际读取日期；同步来源编号检查上限和候选版本/审阅记录。
- 未修改许可证、安装技能、改动现有设计文件或消费项目；不据此宣称画布操作、依赖保留或方法效果已实测。

## 0.1.0-draft.2 — 2026-10-26

在同一审阅候选中补充设计技能，尚未完成独立复核或正式发布。

- 新增 `skills/` 目录：原创 `design-direction-review` 与 `adaptive-ui-review`，包含界面元数据及按需平台来源路由。
- 登记已有 Web、Figma、Apple、设备验证和字体工具的复用边界；不镜像第三方插件、SDK 文件或私人研究资料。
- 增加九个合成边界案例，明确作者推演不等于自动触发测试、独立评估或产品运行验收。
- 补充 OpenAI 技能格式与发现路径来源，扩展结构检查到技能内引用和元数据的定向公开性扫描。
- 原有十章设计方法和项目采用边界保持不变；未安装技能、调整本机配置或建立自动更新。

## 0.1.0-draft.1 — 2026-10-26

首次公开审阅候选，尚未正式发布或批准采用。

- 原创整理十个主题：设计原则、探索、Figma 交接、设计系统、Apple、Android、包容性设计、实现验收、来源管理、采用维护。
- 增加三个记录模板、六个匿名合成案例、公开来源登记与轻量文档检查器。
- 分开官方规范性要求、团队建议、项目选择与未验证项；为平台建议、单位差异、证据范围和许可设置明确边界。
- 未携带第三方资产或文档镜像；不改变现有项目，不设置自动更新。

独立复核和维护者的正式发布决定均待完成。后续修订须记录影响章节、来源差异及兼容性，不把审阅稿悄悄改称稳定版本。

## 未发布的仓库维护 / Unreleased repository maintenance

### 2026-11-03 — GitHub 项目管理与双语协作 / GitHub project management and bilingual collaboration

- 增加等价英文 README、双语贡献与 Agent 维护入口、项目管理约定及 Issue/PR 模板；十章正文与设计资料保持中文。
- 明确任务、PR、里程碑、状态标签、独立复核和授权的关系；保留历史结论、证据限制与许可待定状态。
- 检查器逐项登记新增文件，并仅允许本仓库任务/PR/里程碑链接；继续拒绝未登记的其他 GitHub 路径、带查询参数或身份信息的 URL。
- 验证范围与并行 PR 的双语合并注意事项见 [协作整理验证记录](reviews/2026-11-03-github-management.md)。不更改版本，不安装、不发布、不自动合并。
- 补齐两个表单示例的英文 README 入口与未执行产品检查说明；管理 PR 改为基于表单 PR 的后续审阅，组合内容在功能分支核对，main 保持不变。

- Add an equivalent English README, bilingual contribution and agent entry points, project conventions, and issue/PR templates; retain Chinese design chapters and materials.
- Define the relationship between tasks, PRs, milestones, status labels, independent review, and authorization; preserve historical conclusions, evidence limitations, and pending licensing.
- Register each new file in the checker and allow only this repository's issue/PR/milestone links; continue rejecting other unregistered GitHub paths and URLs with query parameters or identity information.
- See the [collaboration verification record](reviews/2026-11-03-github-management.md) for validation scope and bilingual integration considerations for concurrent PRs. No version change, installation, release, or automatic merge.
- Complete the English README entries for both form examples and their unexecuted-product-check boundary. Review the management PR on top of the form PR, verifying the combined content on a feature branch while leaving main unchanged.

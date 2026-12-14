# 排版、层级与局部润色

分类：`TEAM_RECOMMENDATION`。仅补充与当前问题相关的判断，不是固定风格、数值、技术栈或完整无障碍清单。

本页配合[视觉方向审阅](../SKILL.md#形成判断)使用。按任务讨论[文字角色与密度](#从任务确定文字角色与密度)，在已有方向内做[局部润色](#在已有方向内润色)。来源及未采用项见[下方说明](#原创归纳的来源与舍弃项)。

**Visual review** — This `TEAM_RECOMMENDATION` supplements [visual direction review](../SKILL.md#形成判断) for [type roles and density](#从任务确定文字角色与密度) by task and for [local refinements](#在已有方向内润色) within an existing direction. It prescribes no style, measurements or technology stack and provides no full accessibility audit. Font loading, rendered output and behavior need their own evidence. The [source notes](#原创归纳的来源与舍弃项) identify the limits of reuse.

## 从任务确定文字角色与密度

先辨认用户在操作、检索、持续阅读还是被介绍一个产品。同一页面可以包含不同区域，不要求整页套一种密度。依据当前任务判断哪些信息先被看见、哪些需要一起比较；不要为了制造焦点而隐藏必要数据或把所有按钮都弱化。

检查标题、正文、标签、辅助信息和数值在实际画面中的分工。相邻角色可以通过字重、空间、颜色或位置区分，不只靠增大字号；相同角色跨组件和状态保持一致。沿用批准的字体与 token；系统字体也可以是明确的项目选择，不因“常见”就换掉。只有确实需要表达不同角色时才建议增加字体。

在真实语言与容器中检查换行、行高和行长；中文、混合文字与拉丁段落不共用固定字符数标准。选择会改变结论的长标题、数字、窄窗口和文字放大样本。若有自定义字体，另查回退与加载；没有加载证据就不声称字体交付通过。字号比例、间距基数、圆角公式和动效时长由项目决定。

检查组内关系是否紧密、组间边界是否清楚，必要操作是否容易发现。更疏不必然更高级，更密不必然更高效；记录一屏信息量、滚动与比较成本的取舍。大标题、卡片、色块或动效是否值得加入，要能说明它服务哪项任务或识别特征。

## 在已有方向内润色

定位问题属于组件使用偏差、共享样式偏差还是局部例外，建议改动最小的正确归属；不要为一个例外另造全局 token 系统。比对相邻内容的基线、视觉重心、间距和状态；光学调整需要实际画面，不机械加减固定像素。

颜色继续承担原有的操作、状态、内容和品牌含义。不要为了让页面显得安静而削弱焦点、错误或必要边界，也不要在润色中偷偷换主题、重排流程、删文案或增加动效。确需改变这些决定时，说明原因与授权范围。

实施获准后，用对应画面检查改动，并走受影响的路径：如“打开条目—返回原列表”，或“纠错—首次提交—确认结果”。只测发生关系的状态与输入方式；读屏、真实设备或字体加载等缺证项单独记录，不能由截图或静态规则替代。

## 什么时候可以用图标替代文字

可选案例。合成阅读列表的主操作保留“继续阅读”并配箭头，另外两篇文章尝试用相同的箭头分别表示开始和继续。可以请首次使用者在点按前说出会打开哪篇文章、从哪里开始。如果能从条目上下文认清动作和对象，可以考虑只用图标。容易猜错时，保留可见短标签。已批准的标签若要替换，先把变更列为候选。

| 图形的作用 | 这个案例怎么审阅 |
| --- | --- |
| 列表副操作默认只显示箭头 | 这两个按钮的可访问名称都带上文章名，并分别写明“开始阅读”和“继续阅读”。在触屏默认画面上，动作也要能被认出。若只有悬停才看得懂，保留常显文字。 |
| 书签和分节刻度表达状态 | 书签标出上次阅读的文章，刻度配文字标出读到第几节。两者都作为只读信息呈现，无需新增收藏操作或键盘停靠点。 |

两版使用相同的文章、顺序和打开／返回路径。在窄屏和大字下对照一屏能读到多少内容。用键盘移到最后一项，检查焦点框和提示能否完整留在视口内，以及提示是否遮住标题、摘要或进度。打开文章再返回，检查焦点是否回到原按钮。

2026-11-06 的第二轮合成实验中，末项按钮获得焦点时，文字提示在 4 种窗口宽度下落到了视口外。调整提示布局和滚动留白后，最终 88 项浏览器断言通过。在 390 CSS px 宽、根文字放大至 200% 时，计数换行给介绍文字腾出了空间，图形版的整页高度也比排版版多了 282 CSS px。图标、分组和留白同时有变化。该轮核对了浏览器中的按钮名称，未测首次识别、真实触屏与读屏表现、用户偏好或任务耗时。

## 原创归纳的来源与舍弃项

2026-11-06 定向读取以下固定版本。这里只保留方法层的原创归纳，不复制上游技能、代码、数值表或素材，不运行其工具与委派流程。

- Impeccable：固定提交 `c3bb418ee38ee49a6b999b7752c1368f3123a2bd` 的 [typeset](https://github.com/pbakaus/impeccable/blob/c3bb418ee38ee49a6b999b7752c1368f3123a2bd/.agents/skills/impeccable/reference/typeset.md) 与 [polish](https://github.com/pbakaus/impeccable/blob/c3bb418ee38ee49a6b999b7752c1368f3123a2bd/.agents/skills/impeccable/reference/polish.md) 全文；借鉴文字角色、实际渲染检查及保留已有方向的思路，不采用固定行长/字号、检测器、自动下载、钩子或双 Agent 流程。根 LICENSE 首部标示 Apache-2.0，未逐项审计依赖。
- Interface Design：固定提交 `2f9be3206855bcb2d1d0af262c8bae25cba6658d` 的 [SKILL.md](https://github.com/Dammyjay93/interface-design/blob/2f9be3206855bcb2d1d0af262c8bae25cba6658d/.claude/skills/interface-design/SKILL.md) 全文与根 MIT LICENSE；借鉴产品任务、层级和密度选择的方法，不采用其固定比例、间距、风格禁令、命中区 WCAG 概括、动效数值或专属记录路径。它的产品界面方法不作为营销页或原生平台的统一要求。

外部材料保留原权利。本文件为原创有限归纳，随本技能的 CC BY 4.0 许可提供；链接不表示安装、背书或效果验证。

**Sources and rights** — On 2026-11-06 the review covered the pinned texts above. Impeccable’s full `typeset` and `polish` notes informed type roles, rendering checks and local refinement. Its root license header indicated Apache-2.0. Dependencies were not audited, and fixed metrics, detectors, downloads, hooks and delegation were excluded. The review also covered Interface Design’s full `SKILL.md` and MIT root license. The skill informed the review of product tasks, hierarchy and density. Its formulas, style bans, WCAG target-size summary, motion values and tool-specific record paths were excluded. Its product approach does not prescribe marketing or native UI design.

本包[许可与署名](../SKILL.md#许可与署名--license-and-attribution)只覆盖原创部分。

The package’s [license and attribution](../SKILL.md#许可与署名--license-and-attribution) cover its original synthesis under CC BY 4.0. No external skills, code, tables or assets were copied and no upstream tools were run. Linked material retains its original rights. These references establish no installation, endorsement or measured improvement.

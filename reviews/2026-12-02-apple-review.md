# macOS、Duo 与图形识别的规范复核

2026-12-02，[Issue #29](https://github.com/kairyo/design-standards/issues/29) 记录本轮来由和验收条件。对照基线为 `0.1.0-draft.3` 的 `1e4c18c1a63096c78399e3c844362001d19ae0ee`。以下题设均为原创合成文字；题内作出的判读与产品执行结果分别记录。

## 旧版与候选对照

| 审阅问题 | 基线已有 | 本次增加 |
| --- | --- | --- |
| 桌面任务应查哪条 Apple 指引 | 第 05 章解释可用窗口、导航与任务保留 | [macOS 四项索引](../docs/05-apple.md#macos-桌面控件)把编辑菜单、输入窗口、快捷键、应用设置分别对应到原文和可观察动作。 |
| 展开后看到底部控件，怎样判断 | 第 05 章已有四种窗口条件，第 08 章区分结构扫描和路径操作 | [Duo 合成案例](../docs/08-implementation-acceptance.md#从代码线索复核-duo-导航)用同一条任务追查实际导航、内容动作、目的地与返回，把可能误报的情形写出来。 |
| 图形是否帮助识别 | [视觉方向记录](../templates/visual-direction-record.md)已有识别特征与偏好、理解、完成任务分栏 | 可选地遮住对照副本的一个图形，记录人能否找对入口并说出动作。图标替代文字的取舍仍由 [PR #25](https://github.com/kairyo/design-standards/pull/25) 单独讨论。 |

## 文字案例

同一题设分别对照基线与候选。判据是审阅者能从条文指出适用范围、所需证据和仍待执行的动作。

| 题设 | 作者按候选文字实际判读 |
| --- | --- |
| Mac 编辑器同时打开两份文稿。某面板取得键盘输入，菜单仍属于应用。 | 先辨认接收输入的活动窗口，再在约定的文稿或面板核对结果。菜单所属应用无法证明字符会落在哪份文稿。 |
| Mac 有“拷贝”和“筛选本清单”。有人建议把两项都移到应用设置。 | 在文本上下文分别查菜单和 ⌘C 的拷贝结果。清单的筛选回清单检查，应用级偏好另从应用菜单找。 |
| 只知道代码里有固定底部和固定宽度。实际根页面、构建和窗口方向都未知。 | 可登记源码线索，继续找调用者、渲染条件、实际窗口和目的地。界面及动作都是 `NOT_RUN`。 |
| 外屏根页和内屏横向根页的合成画面，后者仍呈现固定在底部的顶层导航。详情里另有“加入行程”。 | 题设支持记录内屏横向的栏位置差异。“加入行程”由内容拥有，不能据位置报成重复导航。静态画面缺少目的地、展开连续性与返回证据。 |
| 内屏竖向的根页用横向栏。内屏 Split View 中，应用在左时控件在左，移到右时控件在右。 | 按三种窗口条件分别对照 S02，三处位置均符合所述条件。实际点击、目的地与返回另验。 |
| 题面给出连续操作，进入“已存”正确，展开后仍是同一展品，但返回后原筛选被清空。 | 在合成题内，目的地和展品连续性满足约定，返回恢复为 `FAIL`，整条流程不能判通过。 |
| 参与者只说“我更喜欢有插图的版本”，没有指出入口，也没有描述动作。 | 只记偏好。是否帮助识别留待在副本上比较并记录回答；没有依据更改已批准的图形或文字。 |

## 来源与证据边界

[S39](../references/sources.md#s39) 登记四个 Apple 桌面主题的读取范围。[S02](../references/sources.md#s02) 单记本轮实际补读的 Duo 段落。[S40](../references/sources.md#s40) 固定第三方方法的版本，区分作者原创内容和 Apple HIG 的权利。本次没有采入外部技能、代码、图片或 HIG 文本副本。

Mac、Duo 产品操作、模拟器、真机、Figma 和参与者识别测试均为 `NOT_RUN`。文档案例可供采用项目按自身范围选用。

## 作者检查

使用 Python 3.9.6。基线的仓库检查为 61 个必需文件、51 个 Markdown、496 个内部链接和 38 条来源。候选运行 `python3 -B tools/check_docs.py` 通过，计 62 个必需文件、52 个 Markdown、525 个内部链接和 40 条来源。`git diff --check HEAD` 及新增记录的独立空白检查均通过。

另核对新增的章节锚点、中英文 README 的入口一致性、原条文保留情况，以及四个固定外部文件的精确许可清单。将外部技能 URL 的固定 SHA 换成可变分支名时，检查器仍会拒绝该链接。来源正文、权利说明与上表七题另作人工判读。

## 独立复核与修订

另一位审阅者先读三个正文入口，在查看作者记录前固定了四道新题的判读，然后核对完整差异、Apple 五页官方原文、第三方固定版本及许可、双语入口和检查结果。

| 新题 | 独立判读 |
| --- | --- |
| 浮动面板的文本框接收输入，但没有执行拷贝的记录 | 可指出接收输入的控件。菜单与 ⌘C 的结果各自仍为 `NOT_RUN`，需核对粘贴出的文本来自哪个选区。 |
| 一个页尾动作与主栏目同名，只有源码匹配和一张竖向截图，运行配置还可能替换导航栏 | 保留源码与画面上可见的信息。需确认当时的窗口形态、实际渲染者及两个目标，重复、目标错误和路径通过均缺证。 |
| 题面连续记录显示左侧 Split View 应用栏在左缘，返回却落到约定之外的另一条目 | 在这道合成题中，位置子项满足约定，返回子项为 `FAIL`。右侧窗口和其他目的地未查。 |
| 参与者偏爱带图形版，但说不出入口的目的地 | 记录这位参与者的偏好与识别困难。实际操作未做，保留批准稿上的标签。 |

**首轮发现 P2。** 快捷键行原先让两个入口拷贝同一段文字。若菜单成功写入，⌘C 失效，剪贴板仍可能粘出上次的正确文字。修订后每轮都先设置独立于选区的已知旧值，并为菜单与 ⌘C 选不同文字。文字复验中，两次正确写入分别得到“杉树”和“银杏”。若 ⌘C 没有写入，第二轮粘出“旧值”，该子项应为 `FAIL`。这是证据判据的反例，未操作系统剪贴板。

作者用内存中的字符串逐一推演菜单与快捷键分别写入或未写入的四种组合。两项的实际判读在四种组合中均与各自输入一致；任一入口失效时，该子项都能单独识别。修订后重跑仓库检查，计数与前述候选一致。

原审阅者随后独立推演了两个易混淆的组合。仅菜单写入时，菜单通过、快捷键失败；仅快捷键写入时，菜单失败、快捷键通过。审阅者确认 P2 已解决，专项记录与首次判读相符，复跑结构与差异检查通过。本轮文档复核完成。当时相对基线的十个已跟踪文件差异（`git -c color.ui=false diff --no-ext-diff --binary HEAD`）的 SHA-256 为 `5894d39e3d2ded2d237d96b302c8cee7a10929ce9ad543c34efe957bae4e8ef2`；本条新增的复核记录另计。

**English summary.** The author checked seven text cases. An independent reader answered four new cases before consulting this record and identified a stale-clipboard false pass in the Mac shortcut example. The revised procedure resets the initial value and uses a different selection for each command. The author exercised all four write/no-write combinations with strings. The reviewer independently checked the two asymmetric outcomes and confirmed the correction. Document, link and whitespace checks passed. The system clipboard, products, Figma, simulators, devices and recognition with participants remain `NOT_RUN`.

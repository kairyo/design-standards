# Figma 导回后的可编辑性交接

分类为 `TEAM_RECOMMENDATION`。适用于交付双方已约定接手人要在 Figma 继续编辑的内容。由项目选择导回方式。本页只记录本次试改，批准版本、权限与整体交接范围见[第 03 章](../docs/03-figma-handoff.md#一个可实施的交接包)。

[接手人试改](../docs/03-figma-handoff.md#导回-figma-后由接手人试改)关注第二位编辑者能否改字、切状态和调整宽度并保留关联。下表三个合成动作均为 `NOT_RUN`，真实证据留在项目内。

**Usage scope** — This `TEAM_RECOMMENDATION` worksheet applies when the recipient needs to keep editing in Figma after reimport. The project chooses the import method. [Chapter 03](../docs/03-figma-handoff.md#一个可实施的交接包) covers the approved version, permissions and handoff scope, while the [second-editor trial](../docs/03-figma-handoff.md#导回-figma-后由接手人试改) covers text edits, button states, resizing and retained bindings. All three synthetic tasks are `NOT_RUN`, and project evidence stays private.

在项目内填入批准源及版本、导回副本与目标节点、接手人、日期，以及预期保留的母组件、变体、变量和模式。选能代表本次交付的小样，先记初始状态，再由另一位编辑者从交接入口完成下表动作。真实文件和节点的证据留在项目内。

| 接手人操作（合成卡片） | 通过该项需要看到什么 | 实际观察与证据（采用时填） | 结果 |
| --- | --- | --- | --- |
| 将“活动安排”改为“请先查看周末社区开放日的活动安排与入场说明”。 | 直接修改原文字层，读回新文本。若只能替换位图或在上面叠一层文字，这项失败。 | — | `NOT_RUN` |
| 通过导回按钮的实例属性，从默认态切到不可用，再切回。 | 分别在不可用态和切回后的默认态核对母组件与变体。在使用变量的具体属性上读回绑定、模式和局部覆盖，与该状态批准的来源对照。记录失去关联的具体属性。 | — | `NOT_RUN` |
| 保留长标题，缩窄父画板，再恢复宽度。 | 记下项目小样的起始宽度和窄态宽度。此例约定窄时标题换行、按钮随内容下移，恢复宽度后排布随之恢复。记录两态的标题和按钮位置与实际画面。整张卡片等比缩小或裁掉文字都未达到预期。 | — | `NOT_RUN` |

若必要的实例或变量已断开，该项记 `FAIL`，在观察栏写“待重绑”，附批准来源、当前绑定、受影响对象和复验入口。重绑后由接手人重做相关操作并读回绑定，补记新结果。权限等前提不足时记 `BLOCKED` 并写明缺什么。尚未执行的动作保留 `NOT_RUN`。整体结果沿用[验收记录模板](verification-record.md#每项结果)。

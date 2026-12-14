---
name: design-direction-review
description: "Review visual hierarchy, aesthetic coherence and design directions for Web or native interfaces using supplied evidence. Use for visual critique or comparing directions, not build-only work, implementation-only requests or a formal accessibility audit."
license: "CC-BY-4.0; see LICENSE and attribution below."
metadata:
  version: "0.1.0-draft.4"
  provenance: "Original design-standards workflow; not an official platform skill."
---

# 设计方向审阅

把“是否好看”转化为与产品目标有关、能讨论和验证的决定。以下是团队方法建议，不是平台要求；审阅不能自行批准改版或覆盖项目设计真相源。

## 确定比较基准

从已有材料识别受众、关键任务、内容密度、品牌特征、目标平台和不可变更项。区分尚在探索的方向与已经批准的设计；不要让缺陷修复变成品牌重做。只询问会实质改变判断的缺项。

说明实际看到了什么：截图、交互原型、可运行页面、设计文件、源代码或文字描述。优先查看与问题直接相关的画面及邻近上下文；没有画面时，只做概念或源结构分析，不编造视觉观察。仅有截图时，不推断真实字体文件、语义、可点击性或完整任务路径已经验证。

## 形成判断

按任务选择最有解释力的角度，而不是每次填满一张评分表：

- **注意力与任务**：第一眼焦点是否服务当前目的；主操作、内容主次和次要信息是否竞争；空白与密度是否适合真实内容量。
- **视觉语言**：字体角色、对齐、间距、形状、颜色、图标与素材是否形成有意图的关系。优先沿用批准的 token 和组件；不要把渐变、卡片、某种字体或极简风格一律判好坏。
- **内容压力**：选择会改变判断的长标题、空态、错误态、较大文字或本地化样例。区分正常内容与极端输入，不用短占位文案掩盖层级问题。
- **平台契合**：Web 的表达方式不能直接决定原生导航和系统控件；保留平台已有行为及产品识别特征。引用具体官方要求前，核对其来源、版本和适用条件。

把发现分成三类：影响任务完成的问题、偏离已批准设计的不一致、可选择的风格建议。不要把个人喜好伪装成官方要求；没有测量依据时，不给出精确对比度、字号合规或“审美提升百分比”。

涉及排版、产品界面密度或局部润色时，按需读 [视觉细化参考](references/visual-craft.md)，把判断落实到具体文字角色、内容组和状态；普通概念讨论不必展开全部检查。方向需要跨轮保留时，记录受众与任务、气质、文字/颜色角色、密度、识别特征、取舍及依据；已有项目记录可承载，不另建平行设计真相源。

审阅按钮是否保留可见文字时，可直接看阅读列表案例。[什么时候可以用图标替代文字](references/visual-craft.md#什么时候可以用图标替代文字)

## 比较与收敛

方向尚未确定时，以相同内容和任务比较少量有实质差异的方案，例如改变阅读顺序、导航组织或信息密度，而不只是换色。数量由决定难度决定；明确的小修不需要强制多稿。

建议应说明保留什么、改什么、为什么以及代价。局部问题优先提出局部调整；需要替换品牌、控件行为或已有设计决定时，单列待批准取舍。素材许可未确定时，不把参考图、字体或付费组件复制进交付物。

前后对照固定 brief、内容、任务、视口、主题与起始状态，列出真正改变的变量。分别记录可见差异、人的视觉偏好、理解正确性和任务结果；未实际观察的一项保持未验证。自动走通只证明所测路径能运行，同一作者制作与评价的样例不能证明技能带来因果提升；不要求旧版失败，也不把自评分或偏好票当作可用性结论。

## 交付与结束

先给总体判断与最影响任务的发现，再给证据、建议和验证方法。多个发现可用“位置/状态—观察—影响—建议—待验证”的短表；没有实际问题时不制造清单。

明确区分可见事实、推断、可选方向和未验证项。若用户只要求审阅，到建议与缺口即结束；另有实施授权时，按项目流程实施并核对实际画面，不把本次建议写成已完成修改。项目要求的独立审查仍需由独立执行者完成。

## 许可与署名 / License and attribution

本包原创技能文本、引用说明及界面描述元数据采用 [CC BY 4.0](LICENSE)。Copyright (c) 2026 kairyo and contributors。来源：[Design Standards](https://github.com/kairyo/design-standards)。分享时按许可保留署名、来源、许可及免责声明信息，并注明修改；外部链接材料保留原权利。原内容按许可原文“现状”提供。

Original skill text, reference notes, and interface-description metadata in this package use [CC BY 4.0](LICENSE). Copyright (c) 2026 kairyo and contributors. Source: [Design Standards](https://github.com/kairyo/design-standards). When sharing, retain attribution, source, license, and disclaimer information as required, and indicate changes. Linked external material retains its original rights. The original material is provided as-is under the full license.

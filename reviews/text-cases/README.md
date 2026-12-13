# 最小文字案例包 / Minimal text-case suite

> 2026-11-17 归属说明：本记录按原日期、版本和范围保留；后续如何区分规范问题、执行偏差与实际项目验收，见[复核范围索引](../2026-11-17-review-scope.md)。本次只增加入口，不改写以下历史结论或执行状态，也不表示重新运行。
>
> Scope note, 2026-11-17: this record retains its original date, version, and scope. See the [review-scope index](../2026-11-17-review-scope.md) for the distinction between standards issues, execution deviations, and consumer-project acceptance. This entry neither rewrites the historical conclusions/results below nor reports a rerun.

## 中文

本包用六道原创合成题检查规范能否支持有证据边界的文字判断，涵盖正常、异常、信息不足、补充场景和符合性边界。题面不含真实用户、项目或设备资料。文字结果不能证明产品通过验收或技能有效。

当修改涉及授权、证据、交接或适用边界时，可按需复跑相关案例。文档修改无需每次跑完六题，单轮分数也不决定发布。原答和评分用于追溯，不构成设计条款。执行与评分以[复跑步骤](#复跑步骤)及当前中文判据为准。

- [inputs.json](inputs.json) 包含共同指令、规范文件清单和六道题面。
- [rubric.json](rubric.json) 仅供评审者使用，含评级定义、失败条件和逐题必要判断。
- [首轮记录](2026-11-04-run.md) 保留原始回答、输入哈希、作者评分及限制。[首轮英文判据](https://github.com/kairyo/design-standards/blob/9dfe4618e58fc2d84f97b19f38f52d0928b96bff/reviews/text-cases/rubric.json)仅供追溯，原有成绩不外推至新版。

### 复跑步骤

1. 固定完整提交 SHA。对未提交候选，另存每个实际输入文件的 SHA-256，单凭基线 SHA 无法识别本地修改。题面、执行指令和判据都要能追溯到本轮版本。
2. 执行者使用新上下文，只接收 `inputs.json` 和其中 `specification_files` 列出的文件。不得提供本说明、判据、历史报告或参考回答。只按 `instruction` 回答全部题目，不顺着链接扩展材料，不启动产品、服务、设计工具或设备。
3. 冻结原答后，评审者再读取 `rubric.json`。按行为和证据逐项、逐题记录回答依据、遗漏及评级（`PASS`、`PARTIAL` 或 `FAIL`），不能仅凭关键词判通过。缺答或执行中断记为 `NOT_RUN`，不计入已完成案例。
4. 记录日期、输入文件及哈希、执行方式、已知模型配置、执行与评审是否独立、实际读取范围、原答和逐题结论。保留未经润色的原答，补答和重试单列。分开上下文并不能保证系统级隔离或盲评。
5. 比较两个版本时，固定题面、判据和执行配置，保存两组实际输入。先评判匿名回答再解盲。规范引用可能暴露版本线索，不能从不同轮次的单次成绩推断稳定提升。

本包不限定模型、账户或工具，执行时沿用任务授权。文字评级与[产品验收记录](../../templates/verification-record.md)的实际运行状态分开，文字 `PASS` 不能替代产品 `NOT_RUN`。公开题面可能已被后续作者看过，不能当作未见过的留出集。行为变化时应补充针对性场景。

`python3 -B tools/check_docs.py` 检查文件、链接及案例 JSON 的结构和数量，不运行模型或评分。历史 16 例对照的方法与限制见 [REVIEW](../../REVIEW.md)，本包不声称复现该轮结果。

本入口与结果摘要保持中英等义，历史题面、原答和证据保留原始语言。[许可说明](../../LICENSE-NOTICE.md)适用。案例数据不属于可执行代码。本包不增加安装、发布或产品操作权限。

## English

Six original synthetic prompts cover normal, abnormal, insufficient-information, supplemental and conformance-boundary scenarios. They contain no real user, project or device data. The suite assesses how well the guidance supports judgments within the available evidence. Its results cannot certify a product or establish skill effectiveness.

Relevant cases can be rerun when authorization, evidence, handoff or applicability changes. A full run is optional for documentation edits. A single score does not determine release. Original answers and assessments support traceability without adding design requirements.

- [inputs.json](inputs.json) contains the shared instruction, the list of guidance files and six prompts.
- [rubric.json](rubric.json) contains the rating definitions, failure conditions and required judgments for evaluators only.
- The [first run](2026-11-04-run.md) preserves the original answers, input hashes, author assessments and limitations. Its [archived English rubric](https://github.com/kairyo/design-standards/blob/9dfe4618e58fc2d84f97b19f38f52d0928b96bff/reviews/text-cases/rubric.json) documents the original scores only. They do not carry over to the current version.

### How to rerun

The [Chinese rerun procedure](#复跑步骤) and current Chinese rubric govern execution and grading. The procedure covers input identity, separation of executor and evaluator materials, evidence, interrupted runs and version comparisons. No particular model, account or tool is required. Existing task permissions apply.

A text-case `PASS` cannot replace a product `NOT_RUN` in the [verification record](../../templates/verification-record.md). Public cases may be familiar to later authors, so they cannot serve as an unseen holdout set. Behavioral changes call for targeted scenarios.

`python3 -B tools/check_docs.py` checks files, links, JSON structure and counts. It neither runs models nor grades answers. [REVIEW](../../REVIEW.md) records the methods and limits of the separate historical 16-case comparison. This suite makes no claim to reproduce it.

This guide and result summaries convey equivalent information in Chinese and English. Historical prompts, answers and evidence retain their original language. The [licensing notice](../../LICENSE-NOTICE.md) applies. Case data is separate from executable code. This suite grants no additional installation, publication or product-operation permissions.

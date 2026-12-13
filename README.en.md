# Design Standards

[中文](README.md) · [Project management](PROJECT_MANAGEMENT.md) · [Issues](https://github.com/kairyo/design-standards/issues) · [Pull requests](https://github.com/kairyo/design-standards/pulls)

Project introductions, usage guides, revision and source notes, release notes and GitHub collaboration use Chinese and English. The ten chapters, task-specific agent requirements, procedures and acceptance criteria have one authoritative text in Chinese. Bilingual guides refer to the same clauses by number or link. Translation does not expand claims or authorization. [Issue #31](https://github.com/kairyo/design-standards/issues/31) tracks the phased update of existing material.

Cross-project, cross-platform design methods and acceptance guidance. The aim is to ground design decisions, trace implementation, and verify quality, without making every product look the same.

**Version: v0.1 / `0.1.0-draft.3`. Status: REVIEW_CANDIDATE. Checked on 2026-11-17: [Issue #7](https://github.com/kairyo/design-standards/issues/7) is closed within its defined scope of standards review and execution consistency; [tracking issue #1](https://github.com/kairyo/design-standards/issues/1) remains open, and formal release remains undecided. The initial repository-wide independent content review and later increments retain their own versions and evidence, without combining into certification of the current whole repository. Adopting projects own product acceptance. See the [status summary](REVIEW.md) and [review scope and record ownership](reviews/2026-11-17-review-scope.md) for current tasks and historical limitations.**

The earlier adaptive-fidelity and regression guidance completed scoped independent document review, with two findings corrected and re-reviewed. The navigation, material, and prototype increment added on 2026-11-17 completed its first independent document review, and its three findings/suggestions were corrected and confirmed resolved by targeted independent review; see the [review record](REVIEW.md). The corresponding examples retain eight and twelve NOT_RUN execution fields. Bounded evidence from a separate pilot neither overwrites these examples nor automatically becomes a repository closure prerequisite.

This repository supports design planning, handoff, and acceptance for Web/HTML, native Apple clients, and Android. Differences in frameworks, operating systems, fonts, and rendering mean that one set of values or one tool workflow cannot be assumed to fit every project. This is not an official platform standard or a skill package that improves visual quality merely by being installed.

## Where to start

| Task | Entry point |
| --- | --- |
| Define design goals, hierarchy, and brand | [01 Principles](docs/01-principles.md), [02 Exploration](docs/02-exploration.md) |
| Organize Figma and prepare implementation inputs | [03 Figma and handoff](docs/03-figma-handoff.md), [Editable handoff after reimport](templates/figma-editable-handoff.md) |
| Establish a reusable visual language | [04 Design systems](docs/04-design-systems.md) |
| Handle system and window differences | [05 Apple](docs/05-apple.md), [macOS desktop controls](docs/05-apple.md#macos-桌面控件), [06 Android](docs/06-android.md) |
| Design TV apps and verify remote input, focus, and playback | [Apple TV (tvOS)](docs/05-apple.md#tvos), [Android TV](docs/06-android.md#android-tv), [TV design and verification worksheet](templates/tv-design-review.md) |
| Address localization, themes, and accessibility | [07 Inclusive design](docs/07-inclusive-design.md) |
| Move from design to real-product acceptance | [08 Implementation and acceptance](docs/08-implementation-acceptance.md), [Trace a Duo navigation report from code to runtime](docs/08-implementation-acceptance.md#从代码线索复核-duo-导航) |
| Assess source reliability and applicability | [09 Sources and experience](docs/09-reference-library.md), [Source registry](references/sources.md) |
| Adopt, make exceptions, update, or exit | [10 Adoption and maintenance](docs/10-adoption-maintenance.md) |
| Review design direction or adaptive interfaces with skills | [Skills and reuse boundaries](skills/README.md), [Boundary cases](skills/review-cases.md) |

Materials for discussion: [Design brief](templates/design-brief.md), [Adoption record](templates/adoption-record.md), [Verification record](templates/verification-record.md), [Synthetic anonymous cases](examples/anonymous-cases.md), [Complete form submission and correction example](examples/form-submit-recovery.md), and [Stepped-form return example](examples/stepped-form-branch-return.md). The complete example connects chapters 02, 04, 07, and 08; the stepped example adds checks for drafts, active data, and focus when moving back and forth. Example execution fields remain NOT_RUN; the [form record](reviews/2026-11-06-form-validation.md) separately records bounded historical results from an external demo. These examples do not establish that the repository contains a runnable form.

The `skills/` directory contains two self-contained, original review skills. They remain candidates and have not been globally installed, automatically registered, or enabled in existing projects. Existing third-party design plugins are indexed only; they are not distributed here.

Focused additions: [Figma variable-binding and theme-switching example](examples/figma-variable-theme.md) and [Optional landing-page brief appendix](templates/landing-page-brief.md). The former connects samples, consumers, modes, and restoration across chapters 03, 04, and 08; the latter extends chapter 02 with visitor entry context, the primary action, and evidence for claims. Both contain original methods and synthetic content. The variable example retains its own NOT_RUN execution fields; Figma samples from a separate reading pilot do not replace that record. Landing-page effectiveness remains unverified.

The [synthetic adaptive-fidelity and regression example](examples/adaptive-fidelity-regression.md) connects source versions, image roles and proportions, scroll cues, adjacent layouts, and state preservation, using the existing verification template for a coverage matrix. All eight product checks remain `NOT_RUN`; it prescribes no device dimensions, card ratios, reveal amounts, or column counts.

The [synthetic adaptive-navigation, material, and prototype example](examples/adaptive-navigation-materials.md) adds control semantics, nested materials, actual click regions, destinations and return state, background/foreground responsibilities, and tool recovery. All twelve execution checks remain `NOT_RUN`. Full structural inventories, visual samples, and exercised paths have separate coverage records; project parameters and tool success do not substitute for general methods or product acceptance.

Visual-method additions: [Visual-direction record](templates/visual-direction-record.md) and [Historical verification and current integration](reviews/2026-11-06-visual-craft.md). Selectively synthesize typography, product hierarchy, and local-refinement methods from pinned sources; separate synthetic browser results from human preference/comprehension evidence. The skill remains uninstalled.

## Four distinct claim categories

- `OFFICIAL_REQUIREMENT`: an official normative requirement with a clear source and applicability conditions. Not every official recommendation belongs here.
- `TEAM_RECOMMENDATION`: a method proposed by this repository, including selective adoption of official design advice. It is not an official endorsement.
- `PROJECT_CHOICE`: brand, languages, scope, values, technology, and process decided by an individual project.
- `UNVERIFIED`: a claim without an adequately read source or corresponding verification evidence. It cannot support acceptance sign-off.

Record source reading, recommended adoption, project approval, and implementation acceptance separately. The default category in the chapters is `TEAM_RECOMMENDATION`; other categories are explicitly marked where applicable.

## Boundaries

This repository changes no existing project's designs, rules, or permissions. A project must explicitly select chapters, pin a full commit SHA, and resolve conflicts before adopting them. An update here must not automatically overwrite frozen designs.

This repository does not standardize models, accounts, permissions, memory, personal settings, engineering pipelines, or database rules, and grants no additional publication authority. Work continues to follow the current project's management and safety requirements.

Only original methods, public source links, and short applicability notes belong here. The repository contains no private project identifiers, real user data, design files, fonts, icon packs, third-party document mirrors, or SDK exports.

## Maintenance and status

- [Standards review, execution deviations, and project acceptance](reviews/2026-11-17-review-scope.md)
- [GitHub project management and bilingual conventions](PROJECT_MANAGEMENT.md)
- [Project tracking issue](https://github.com/kairyo/design-standards/issues/1), [Milestones](https://github.com/kairyo/design-standards/milestones)
- [Collaboration maintenance verification record](reviews/2026-11-03-github-management.md)
- [Variable example and landing-page appendix verification record](reviews/2026-11-05-figma-landing.md)
- [Form correction and acceptance-criteria verification record](reviews/2026-11-06-form-validation.md)
- [Repository-wide independent content review](reviews/2026-11-04-repository-review.md), [Minimal text-case suite](reviews/text-cases/README.md)
- [Contributing and publication checks](CONTRIBUTING.md)
- [Agent maintenance instructions for this repository](AGENTS.md)
- [Changelog](CHANGELOG.md)
- [Review record and outstanding work](REVIEW.md)
- [License scope and attribution](LICENSE-NOTICE.md), [Third-party notices](THIRD-PARTY-NOTICES.md)

This version's original documentation, templates, examples, and skill text use [CC BY 4.0](LICENSE); original checking code uses [MIT](tools/LICENSE). See the license notice for file scope, attribution, and third-party exceptions. Contributors provide material they are entitled to submit under the corresponding license. License grants and quality acceptance are recorded separately; this review candidate makes no claim of adoption by any production project.

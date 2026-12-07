---
name: writing-spec
description: Probe requirements and architectural decisions with structured questions, then write one approved spec.md containing user stories, EARS acceptance criteria with inline verification, architecture decisions, risks, and tasks. Request explicit Spec approval before execution.
---

# Writing Spec

## Shared policies

Read [risk-policy.md](../using-lazyspec/references/risk-policy.md), [approval-policy.md](../using-lazyspec/references/approval-policy.md), [doc-policy.md](../using-lazyspec/references/doc-policy.md), and [delivery-loop.md](../using-lazyspec/references/delivery-loop.md) before this workflow; resolve them relative to the directory containing this `SKILL.md`. risk-policy.md separates risk-based verification from decision-based approval; approval-policy.md governs explicit approvals, materiality, and the single-body contract; doc-policy.md keeps the single artifact minimum-sufficient; delivery-loop.md defines executable success criteria, per-task basic checks, and final Feature Verification.

## Deterministic helpers

Run these with Python 3; a non-zero exit blocks and means fix the reported code, never the checker.

- `scripts/spec_scan.py scan-specs --changed [--since <rev>] [--feature <f>]` — changed peer Specs with content hashes.
- `../using-lazyspec/scripts/lazyspec.py check --feature <f> --stage plan` — contract gate.

If Python 3 or the scripts are unavailable, perform the same steps manually and report the degradation.

## Language and paths

- Keep instructional prose in this Skill and its resources in English.
- Write all user-visible prose in generated `spec.md` content in Chinese, including the title, headings, goals, user stories, EARS criteria, decisions, risks, and tasks.
- Preserve project-specific names, code identifiers, filenames, and stable `S`/`R` IDs.
- Resolve supporting resources (`spec-prompt.md`, `spec-template.md`) and `scripts/spec_scan.py` relative to the directory containing this `SKILL.md`.
- Resolve `specs/{feature_name}/spec.md` against `ACTIVE_PROJECT_ROOT`, defined by `using-lazyspec` as the user's project working directory at session start. Never use this Skill's directory, its repository, or a Plugin cache as the project root. If invoked directly and the session working directory is unavailable or ambiguous, ask for the project root before writing.
- Require explicit approval of `spec.md` before routing to execution. Never infer approval from file existence.

## Uncommitted Spec Boundary Check

Before design probing for a new or revised Spec, inspect changed peer Specs:

1. **Discover**: run `spec_scan.py scan-specs --changed --feature <current-feature>`. It excludes the current Spec, deleted files, `specs/archived/`, and `specs/retired/`, and reports each candidate with a content hash. If Git is unavailable or the project is not a Git repository, report the limitation in Chinese and continue with visible project evidence.
2. **Read**: open each candidate's complete working-tree content, not only its diff. Use goals, responsibilities, interfaces, data, and constraints to identify related Specs; skip unrelated ones. Include incomplete drafts and completed designs. File existence or `status: proposed` establishes neither approval nor implementation.
3. **Reconcile**: for related Specs, check overlapping responsibilities, conflicting interface or data ownership, circular dependencies, reliance on another Spec's internals, and contradictory constraints. Prefer explicit ownership and dependencies through defined contracts. Preserve necessary dependencies; do not introduce abstractions or split features merely to claim decoupling.
4. **Parallel readiness**: prefer designs that allow related Specs to be implemented and verified in parallel. Distinguish a dependency on an agreed interface/data contract from a need for another Spec's implementation artifact; with defined contracts, prefer independent implementation and contract substitutes for local verification, which never proves cross-Spec integration. Shared files or business relationships alone do not justify serialization. Resolve unclear ownership before claiming readiness; never invent another draft's API. For an unavoidable implementation dependency, name the required artifact and why parallel implementation is infeasible.
5. **Conflict routing**: resolve conflicts in the current Spec first, defining its responsibilities, exclusions, dependency contracts, and relevant absence/failure behavior. Reference the owning Spec instead of duplicating its contract. If resolution requires materially changing another Spec, explain the conflict and proposed coordinated change and ask under approval-policy.md before that dependent work; do not modify other Specs by default or silently choose a conflicting design.
6. **Recheck before approval**: after saving the current Spec, rerun discovery with `--since` against the recorded hash and reassess new, changed, renamed, or removed peers and any resulting boundary decisions. Resolve material conflicts before presenting the file for approval. Record relevant boundaries, contracts enabling parallel verification, and justified implementation dependencies concisely in the current Spec's `决策` section; with no related Specs, continue normally without an extra section or table. Do not create another artifact, status field, approval gate, or orchestration workflow for this check.

## Structured Probing (/grill-me Style)

Instead of mechanical, one-by-one incremental confirmations, `writing-spec` conducts a structured decision interview:

1. **Inspect and Research**: Complete the Uncommitted Spec Boundary Check, then inspect the user's request, project architecture, and relevant existing codebase facts before asking. For each material implementation approach, assess in order: existing project capabilities and dependencies; platform, standard-library or framework capabilities; external tools, libraries or packages; and custom implementation. This is an investigation order, not a mandatory preference or a requirement to add a dependency. Consider only meaningful alternatives for the problem.
   - For a prospective external dependency, assess fitness, compatibility, maintenance, license, major security risks and integration cost proportionately. For an external service, also identify data sharing, cost and credential requirements. Distinguish verified facts from assumptions and mark unavailable information as unverified; never invent evidence or imply research was completed when it was not.
   - Discuss material implementation choices with the user before generating the Spec, including important new dependencies, external services, custom implementations with significant maintenance cost, or meaningful trade-offs. Present a justified recommendation and alternatives as part of the relevant design question. Routine use of established dependencies, suitable standard libraries or trivial custom logic needs no separate question unless material or reserved by the user.
2. **Identify Branches of Decision Tree**:
   - Scope and boundaries (what is in, what is explicitly out);
   - User stories and observable outcomes (EARS scenarios);
   - Architecture and component relationships;
   - Competing approaches, implementation sources and technical trade-offs when material (Alternatives Considered);
   - Invariants, risks, and negative guarantees;
   - Verification depth and the critical operations execution must not perform without authorization.
3. **Ask One Focused Decision Question at a Time**:
   - Use the available user-question tool (following approval-policy.md's `How to ask`).
   - Format questions as structured single-choice or multi-choice options with a justified `(Recommended)` prefix on the best option.
   - Explain the trade-offs and consequences concisely.
   - Wait for the actual answer before proceeding down that branch of the design tree.
4. **Conclude Probing**: Once material requirements, design decisions, and verification depth reach a shared understanding, ask whether the user has additional constraints or is ready to generate `spec.md`.

## Document Contract

Read [spec-prompt.md](spec-prompt.md) for content rules and [spec-template.md](spec-template.md) for the canonical frontmatter and document shape before drafting. Together they define the single planning artifact; do not maintain another schema here.

- Create exactly one artifact: `specs/{feature_name}/spec.md`. Do not create `plan.md` or a separate verification file.
- **Contract zone** — `目标与范围`, `结构图`, `用户故事`, `验收标准`, `决策`, `风险与否定性保证`, `任务`. It captures the approved contract and associated execution details. Follow [Materiality](../using-lazyspec/references/approval-policy.md#materiality) for changes after approval.
- **Structure diagram** — `结构图` is mandatory and contains exactly one non-empty Mermaid block. It shows the feature boundary, affected components, material dependencies, primary flow, and material failure/recovery paths. It may not introduce behavior absent from the user stories, acceptance criteria, or decisions, and it never replaces a distinct acceptance, decision, risk, or verification item. Draft it after material decisions converge and keep structural relationships out of the surrounding prose.
- **Execution zone** — `执行记录`. It is the only section execution may freely update.
- Use the shared [Feature Verification](../using-lazyspec/references/delivery-loop.md#feature-verification-artifact) rules to design the `验证` column of `验收标准`.
- Apply the section shape and size budget from `spec-prompt.md`; compress by merging duplicates and removing narration, never by dropping distinct acceptance behavior.
- Record the risk assessment required by risk-policy.md in the `风险与否定性保证` table.

## Task Design

- Decompose tasks as independently deliverable behavior slices, not by file or layer (e.g. "create models", "create controllers").
- Each task references the `R` IDs it satisfies and states its lightweight basic check (syntax/compile check, command probe, or focused basic test).
- Keep broader coverage in Feature Verification, not in each task's basic check.
- Keep one task per line; do not restate the acceptance scenario or verification text.

## Approval Gate

1. Write the complete `specs/{feature_name}/spec.md` under `ACTIVE_PROJECT_ROOT`.
2. Run the plan-stage check and resolve every reported code. A passing check is not approval.
3. Complete the pre-approval recheck in Uncommitted Spec Boundary Check, then present the saved file link to the user and request explicit approval under approval-policy.md:
   `"请审阅规范文件 specs/<feature>/spec.md；是否批准其中的目标、结构图、用户故事、验收标准、架构决策、风险、任务拆解与验收方式？"`
4. Await explicit approval before handoff to `executing-plan`.

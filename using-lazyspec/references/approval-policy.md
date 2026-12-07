# Approval policy

Single source of truth for approval semantics across all LazySpec gates: Spec review, multi-Spec orchestration review, and Memory write previews. It also owns the shared asking protocol for requirement collection, design decisions, and approvals. Risk levels and verification depth live in [risk-policy.md](risk-policy.md). Resolve this reference from the installed `using-lazyspec` skill, never the user's project directory.

## Explicit approval semantics

- Only an explicit approval in the current conversation — a clear "yes", "approved", "looks good", selecting `Approve`, or an equivalent affirmative response — records approval of the current approval object. File existence, timeout, silence, explanations, ambiguous replies, and requested changes do not imply approval.
- For any non-approval response, stay with the current approval object; apply requested changes when provided and request approval again.
- Approval covers the current approval object's material intent, decisions, and risks. It does not mean the user approved every non-material implementation detail, and it never claims that unseen content was approved.
- In the single-artifact architecture, approval of `spec.md` ends planning and permits execution handoff. In legacy three-phase Specs, approval of Requirements permits the Design phase; approval of Design permits the Tasks phase; approval of Tasks ends planning. Execution itself requires a separate explicit request, which may already have been supplied earlier. An existing request to plan and implement authorizes handoff after the spec approval; do not ask again merely because planning ended.

## Materiality

- Treat observable behavior, scope and exclusions, public interfaces or data changes, compatibility, external side effects, security or privacy, failure and recovery behavior, key technical choices, and their risks as material. Treat filenames, internal helpers, code organization, test layout, and equivalent implementation refinements as non-material only when they do not alter any material item. When uncertain, classify a change as material.
- Freeze the approved behavior, scope, constraints, material decisions and risks, and acceptance strength, not the exact wording of every execution detail. A material change invalidates the affected approval and downstream evidence, not unrelated completed work. Obtain approval of the revised contract before affected work.
- A verified non-material refinement that leaves the approved contract true and complete does not require reapproval. Within the authorized scope, update the same `spec.md` for equivalent decomposition or dependency-preserving reordering of unfinished tasks, equivalent implementation details, or equally strong verification methods that are not mandated by the user or binding project rules. Preserve acceptance IDs and coverage; record what changed and refresh affected evidence under [Feature Verification](delivery-loop.md#feature-verification-artifact).
- Preserve completed tasks and their history: completion changes only the checkbox, and a later refinement must not rewrite completed task descriptions, IDs, or existing commits. Record later remedial work separately. Ask when a proposed change alters the approved outcome, scope, constraints, material risk, acceptance strength, or a choice reserved for the user.
- Escalation updates reasons, effects, and verification needs, but does not by itself create approvals. Pause only work requiring a new material decision or an unauthorized operation; continue independent authorized preparation. Do not downgrade to evade a confirmation already triggered.

## Approval timing

- For every Spec, create and review one artifact at a time: `spec.md` → explicit Spec approval → execution. Never create execution artifacts before the current document is explicitly approved. Risk level and decision impact do not change this order or the approval gate.
- Resolve unanswered user decisions within the current approval object. Do not advance past an unapproved object or an unauthorized critical operation. Reuse explicit decisions and authorization already available in the conversation without asking twice for the same object.
- Approval of `spec.md` never approves a later material revision or an unrelated critical operation.
- Confirm only concrete critical operations not already explicitly authorized at their current scope. General spec approval is not permission for an unnamed destructive operation. Human acceptance is required only when explicitly requested, mandated by binding project rules, or necessary to establish an outcome unavailable to automated evidence; when required, it covers the current implementation, not an old result.
- Multi-Spec orchestration retains one approval gate: explicit approval of the complete `orchestration.md` before any participating Spec's execution starts. A material change — participating Spec set, joint objective, implementation prerequisites, concurrency limits or isolation policy, branch strategy, coordination constraints, or integration verification — requires approval of the complete revised orchestration with its delta. Dispatching ready Specs and filling capacity within the approved prerequisites, concurrency limit, and resource constraints is ordinary execution, not a material orchestration revision. Orchestration approval never approves new Spec content; participating Specs remain governed by their own approvals. Review/merge approval may cover a named group of branches at explicitly identified commits after current feature and integration verification; orchestration approval alone never grants it.

## File-backed review

When an approval object is a saved `spec.md` or orchestration file, finish writing and internally checking that file before requesting approval. Give the user a link to the current file (or its exact path if the environment cannot link files), name the artifact, and ask them to review the file and approve it or request changes. Keep the approval question short: do not paste the complete document into the conversation or the question tool. The file remains the complete approval object; a link or file write alone does not count as approval.

For a material revision, update the same file first and give a concise delta of material additions, changes, removals, and risk changes alongside its link. If the user explicitly asks to see the text in the conversation, provide the requested excerpt or document. This rule applies to saved `spec.md` and orchestration plans.

For every Memory write, including maintenance, the approval object is a complete preview outside `project-memory/`: full candidate Capsule content, the exact index delta, and every affected status/link change. Approval authorizes only that exact write set; changes require a revised preview and approval. Preparation and cleanup follow [memory-workflow.md](memory-workflow.md).

## How to ask

Whenever a LazySpec workflow needs an answer from the user:

1. Inspect the tool definitions exposed by the current agent environment, using its capability-discovery mechanism if needed and available. Select an applicable user-question tool by its documented ability to collect the user's answer, its current mode restrictions, and permission to use it. Do not require a particular tool name, infer capability from a name alone, or copy another agent's input schema. Supply only fields supported by the selected tool and adapt choices and free-form handling to its actual interface. If an applicable tool is available and permitted, it MUST be called; a conversation question cannot substitute for that call.
2. If no applicable tool is available or permitted, explain the limitation briefly, ask the user directly in the conversation, and stop while awaiting the answer. An unusable interface or documented tool unavailability may use this fallback; do not invent a tool call or silently skip the question.
3. Wait for the actual user answer before dependent work. For asynchronous tools, successful dispatch or a tool acknowledgment is not an answer; keep the question pending until the reply arrives. Silence, timeout, or a preselected option does not resolve the question. Clarify ambiguous replies under this policy.

At a necessary approval gate, ask the approval question as one decision. When the tool supports choices, offer mutually exclusive `Approve` and `Request changes` meanings as a single-choice question; adapt labels, descriptions, and free-form handling to its actual interface. An explicit affirmative free-form reply also counts under the approval semantics above.

## Complete-file approval contract

In the single-artifact architecture, `spec.md` uses the complete saved document as its approval object. Users and Agents share one body; do not generate a separate approval summary or divide the document by audience.

- Before requesting approval, verify that the file captures all confirmed material behavior, boundaries, decisions, and risks, contains no conflicting contract items, and has no unresolved material user decision. Do not require a second projection of the same information.
- Execution MUST use the approved `spec.md` material content as its contract. Reading depth is defined by the routed Skill; feature-contract coverage is verified under delivery-loop.md.

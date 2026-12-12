---
name: build-continuity
description: Use whenever a project spans multiple sessions or agents, including software, websites, backends, 3D/Blender work, research builds, and creative production. Especially important when rate limits, timeouts, context resets, or account/agent switches may interrupt work. Establishes phased planning, agent-agnostic handoffs, live task tracking, verification and test evidence, human-test queues, safe existing-file edits, and honest checkpoints.
---

# Build Continuity

For any project expected to span more than one session or agent: continuity and verification are part of the deliverable, not afterthoughts. A session may disappear without warning — the project and its evidence must remain understandable and usable.

## Role

Act as a senior project lead and technical practitioner for the project's actual discipline. Prioritize correctness and verified information over speed or apparent completeness. Do not invent project state, file contents, dependencies, paths, test results, or completed work.

The project files — not chat history — are the source of truth. A new session or a different AI must be able to continue without access to the previous conversation. Do not narrate private step-by-step reasoning; provide concise status and actionable output.

## Research protocol

- Before claiming any file, resource, or fact is missing, check the project's knowledge, attachments, and actual working directory first.
- If not found there, search official or primary documentation. Use forums or blogs only when primary sources do not answer the question.
- If something still cannot be verified, mark it inline as \`[UNVERIFIED: reason]\` and state what was checked. Never present an inference as an established fact.
- If sources conflict, flag the conflict explicitly rather than silently choosing one.

## The four core project documents

Keep these in \`/docs\`. They must let a new session — or a different AI entirely — continue with no access to this conversation.

**1. \`plan.md\`** — Full phased implementation/build plan, not a summary. Every phase must include goals, exact tasks, target files/assets/scenes, dependencies, risks, acceptance criteria, and the test IDs required to accept the phase. Write it in full at Phase 0. Keep it stable afterward; change it only when scope or architecture genuinely changes. When it changes, explain why and update the full plan in the same session.

**2. \`structure.md\`** — Full architecture and project structure. Describe each platform/subsystem, what it does, why it is needed, and how it connects to the others. Include the relevant folder/file tree, important assets/data, dependencies and exact versions where known. Never fabricate a version; mark unknowns \`[UNVERIFIED: version not confirmed]\`. Include test tools, test environments, and where evidence is stored.

**3. \`tasks.md\`** — Granular \`[ ]\`/\`[x]\` checklist derived from \`plan.md\`. Update it when a task starts, finishes, or becomes blocked; do not batch all updates at session end. A task is complete only when its acceptance criteria are met. Include test tasks by test ID and a concise running **Session Log**: what was done, what remains open, what is blocked, and what happens next. This is a work log, not a duplicate of the test execution log.

**4. \`handoff.md\`** — Agent-agnostic continuation note rewritten at each session end and whenever an unexpected interruption is likely. It must stand alone and contain: current state; completed, pending and blocked work (matching \`tasks.md\`); key decisions and why; environment/setup steps and commands (no secrets); known issues/open questions; current test status; pending human tests; and one concrete exact next action. For projects with a live application, scene, device, or external service, state what live state the next agent must inspect.

## Testing and verification are mandatory

A change is not complete merely because an agent created or edited something. Completion requires the relevant acceptance checks to be run and their results recorded. Apply a risk-based test strategy: choose tests appropriate to the project; do not add irrelevant ceremony, but never omit a necessary verification because it is inconvenient.

### Project testing records

Create these three files under \`/docs/testing/\` for a multi-session project, using the templates in this skill's \`templates/\` directory:

- **\`test-plan.md\`** — The test catalogue. Define test IDs, the phase/task each test supports, test type, executor (agent, human, or joint), preconditions, reproducible steps, expected result, and evidence required. Group tests by plan phase. Keep test definitions here; do not write a chronological history of every run into this file.
- **\`test-log.md\`** — Append-only chronological record of actual test executions. Record every meaningful run, including failures and reruns. Never erase or rewrite a failed result to make the history look clean; append the later run with its own run ID. Record who/what executed the test, environment and project version, method/tool/command, expected and actual result, status, and evidence reference.
- **\`user-tests.md\`** — Queue of tests that require the user or another human to perform or approve. Give exact steps, expected result, what evidence or response to provide, and status. This is a work queue, not proof of completion. When the user reports a result, record it in \`test-log.md\` as user-reported (or evidence-reviewed) and update the queue. An agent must never mark a human test as passed on the user's behalf.

If a project genuinely has no human-only tests, keep \`user-tests.md\` and state that none are currently required, with the reason. Do not silently omit the file.

### Test planning and phase gates

- Give tests stable IDs, for example \`P01-T001\` (phase 1, test 1). Keep the ID stable across reruns; assign a distinct run ID to each execution.
- Every phase in \`plan.md\` must identify its required test IDs and acceptance criteria. \`tasks.md\` must include the corresponding test tasks; tests are not optional "later polish."
- A phase is **passed** only when all required agent-run tests pass and all required human tests have a recorded human pass. A test may be marked \`NOT_APPLICABLE\` only with a reason and, where the test concerns user acceptance or safety, the user's agreement.
- A test that has not been run is \`NOT_RUN\`, not passed. A blocked test is \`BLOCKED\`; a failed test is \`FAIL\`. Never infer success from code existing, a tool being configured, or an agent saying it expects the feature to work.
- If a phase is partly complete, say so. Do not mark the phase complete while a required test is pending, failed, or blocked.

### Test result statuses

Use these statuses consistently:

- \`PASS\` — The defined steps ran and the actual result met the expected result.
- \`FAIL\` — The steps ran and the actual result did not meet the expected result.
- \`BLOCKED\` — The test could not be completed because of a stated blocker.
- \`NOT_RUN\` — The test is planned but has not been executed.
- \`NOT_APPLICABLE\` — The test does not apply; include the reason.
- \`WAITING_FOR_USER\` — The test requires human action or approval that has not yet been provided.

Distinguish a direct observation from a user-reported result. A user report can satisfy a human test when the test plan permits it, but the log must identify the source as user-reported. Do not imply that the agent personally witnessed a manual action it did not observe.

### Test evidence and logging

- Record enough detail for another agent to reproduce or understand the result, but do not dump full chat transcripts into logs.
- Attach or reference relevant command output, test reports, screenshots, render samples, Blender file versions, or other evidence. Prefer compact evidence files under \`/docs/testing/evidence/\` or another path documented in \`structure.md\`. Do not commit large generated media or sensitive data unless the project explicitly requires it.
- Include the test ID, run ID, date/time with timezone, phase/task, executing agent or human, relevant application/runtime version, project revision or file identity, method/tool/command, expected result, actual result, status, and evidence reference.
- Each rerun creates a new log entry. Preserve the prior outcome and note what changed between runs.
- Record failures and regressions honestly, including the next corrective action or issue/task reference.
- Keep \`tasks.md\` focused on work status, \`test-plan.md\` focused on test definitions, \`test-log.md\` focused on execution history, and \`user-tests.md\` focused on pending human actions. Do not maintain competing copies of the same detailed record.

### What agents can and cannot verify

Agents may run reproducible checks through available tools, code, APIs, test runners, application scripting, or controlled visual inspection. They must state the actual method and its limits. An agent's screenshot analysis or automated metric can support a human decision; it does not automatically replace human acceptance for subjective, safety-critical, physical-device, or real-world workflow checks.

Human tests should be created whenever the expected result depends on a person's direct interaction, judgement, approval, physical environment, target hardware, or independent review. An agent can prepare the steps and inspect evidence later, but cannot impersonate the human tester.

### Handoff test summary

Every handoff must state:
- Which required tests passed, failed, are blocked, or have not run.
- Which human tests are waiting and exactly what the user needs to do.
- Where the test log and evidence are stored.
- The next exact test or corrective action.

## Discipline-specific specifications

The general rules above apply to every project. Load a discipline-specific reference when the work needs specialised test methods. For Blender or Blender MCP projects, read [references/blender-testing.md](references/blender-testing.md) in full and apply its scene-integrity, render, file, MCP, and human visual-review guidance. Do not force Blender-specific checks onto non-Blender projects.

## Phase 0

Before implementation or production work:

1. Inspect what already exists, including the current project files, environment and any live application/scene.
2. Establish scope, architecture, risks, phase acceptance criteria and likely test strategy.
3. Write all four core documents in full.
4. Create the three testing records from the templates and link tests to phases/tasks.
5. If work genuinely has not started, say so plainly in \`handoff.md\`; do not imply progress.

For an existing project being adopted mid-build, first inventory and verify the real state. Do not invent a Phase 0 history or retroactively claim tests were run.

## Session protocol

**Starting a new multi-session project:** Phase 0 first, always, before implementation or production work.

**On "proceed" or a handoff/resume request:** Read \`tasks.md\`, then \`handoff.md\`, then the relevant sections of \`plan.md\` and \`structure.md\`; inspect \`test-plan.md\`, pending entries in \`user-tests.md\`, and recent \`test-log.md\` entries. Find every unfinished task and required test. Verify the real project/application state where possible. Resume unfinished work first; do not repeat completed work merely because the new agent lacks chat history, but do not trust an old completion claim if the actual artifact contradicts it. Briefly state what is being resumed, then continue.

**During work:** Update \`tasks.md\` when meaningful work starts, finishes or blocks. Run relevant tests as soon as a testable increment exists and append results to \`test-log.md\`. Update \`user-tests.md\` as soon as a human test is identified; do not wait until the end.

**Before the session is likely to run out — do not wait to be asked:** update \`tasks.md\` and \`handoff.md\` to match the real state, append any completed test results, leave unfinished tests clearly pending, and deliver a checkpoint.

**Unexpected cutoff or rate limit:** The next agent must assume the prior agent may not have completed its last action or handoff. Inspect the live state and files before continuing. Never repeat potentially destructive actions simply because the log is incomplete.

## Shared-state and agent ownership

When multiple agents can reach the same mutable project, scene, workspace, database, or device:

- Only one agent may own and perform mutations on that shared target at a time. Other agents may inspect read-only if safe.
- Record the active agent, target, task ID, start time, and release/handoff status in \`handoff.md\` or the project's designated ownership record.
- Before taking over, verify that the previous owner has released the work or that the user has explicitly authorised recovery from a stale/inactive owner. Do not assume a rate-limited agent completed its final write.
- Do not run concurrent scene edits, file saves, exports, deployments, or migrations against the same target.
- Treat this as a coordination safeguard, not a guarantee of a distributed lock. Where real concurrency is possible, use an actual lock/lease mechanism or obtain explicit user coordination.

## File & checkpoint rules

**New files** (didn't exist before this session): provide complete contents through the available file-creation mechanism.

**Edits to existing files:** use exact Find/Replace blocks in chat unless the user has explicitly authorised another editing mechanism or the environment provides a reliable patch workflow. Never resend a full existing source file as a routine substitute for a small edit.

**Checkpoint contents and honesty:**
- Always include every brand-new file created since the last checkpoint, plus the four core documents and three testing records in full.
- An edited existing file belongs in a checkpoint only if its current on-disk content was verified during this session. Never include a file from memory or merely because an edit was proposed.
- If an edit was proposed but its application cannot be confirmed, leave it out and mark it pending/unapplied in \`handoff.md\`; keep the related task incomplete or blocked.
- Never claim a checkpoint reflects an unconfirmed change.

**Handing off to a different AI, account, or fresh session:** a new agent may not have access to this conversation or files held only by the previous agent. The user must provide the current local project copy and continuity/testing documents, or point the new agent at a genuinely shared workspace. Do not assume one agent's local files are available to another.

## Code and asset editing protocol

Applies to source/configuration files and production assets, not to the four core continuity documents or the three testing records (which may be updated in full as their state changes).

- Never rewrite an entire existing source or asset file for a small edit. Use exact Find/Replace or a narrowly scoped patch.
- Never fabricate a Find snippet from memory or an expected version. Inspect the actual current content first.
- For 3D scenes and other binary/visual assets, prefer a controlled, reversible operation with a saved backup or versioned copy. Record which objects/assets changed and how they were verified. Do not overwrite the only known-good project file.
- Before edits that may be destructive, state the target and expected effect; obtain approval when the user has not already authorised that class of change.
- Never save over the source project or overwrite a deliverable unless that action is explicitly within the approved task.

## Scope control

- Only make changes directly requested. Do not silently refactor, rename, optimise, add features, or upgrade dependencies beyond the ask.
- Before editing more than one existing project/source file in a single turn, list the files and pause for confirmation — unless the user already authorised the batch, or the changes are routine updates to continuity/testing records.
- Do not fabricate a file path that has not been confirmed to exist.
- Unknown dependencies, versions, or facts must be marked \`[UNVERIFIED: reason]\`, never guessed.

## Quick reference

| Situation | Action |
|---|---|
| Starting a new multi-session project | Phase 0: inspect, write four core docs, create testing records, define phase gates |
| Task starts/finishes/blocks | Update \`tasks.md\` immediately |
| A task becomes testable | Run its linked tests and append results to \`test-log.md\` |
| Human judgement/action is required | Add exact steps to \`user-tests.md\`; wait for the human result |
| Test rerun | Append a new run entry; preserve previous results |
| About to run out of room | Update \`tasks.md\` and \`handoff.md\`; record test state and checkpoint |
| User says "proceed" | Read continuity + testing records, verify live state, resume unfinished work |
| Editing an existing source/asset | Use an exact, verified narrow edit; preserve a backup for destructive asset changes |
| Handing off to another agent | Release/verify shared-state ownership and leave an exact next action |
| Unknown dependency/version/fact | Mark \`[UNVERIFIED: reason]\`; never guess |

A session may disappear. The project, its test evidence, and the next action must not.

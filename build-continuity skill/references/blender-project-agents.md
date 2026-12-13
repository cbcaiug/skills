# Blender Workspace Agent Instructions

This file is the canonical shared Blender workspace AGENTS.md. Copy it unchanged to the Blender workspace root as:

/home/derrickm/cbcaiug/projects/blender/AGENTS.md

If the workstation's projects root changes, update the path in this file and in the user's machine-specific development-environment instructions. Do not silently assume this path exists on another machine.

This reference is part of the build-continuity skill. For every Blender project, agents MUST read this entire reference and the Blender Testing Specification before Phase 0, before resuming, and before any Blender work. A project-level AGENTS.md does not replace this file.

## 1. Scope and workspace

Canonical Blender projects root on the user's workstation:

/home/derrickm/cbcaiug/projects/blender/

All Blender, 3D modelling, animation, simulation, rendering and Blender MCP projects belong under this directory unless the user explicitly specifies another location.

Rules:

- Before creating a project, inspect the Blender projects root for an existing matching project. Do not create a duplicate because the current conversation lacks history.
- Preserve established project paths. Never move, rename or reorganise an existing project without approval.
- Keep each project's scenes, assets, scripts, renders, exports and continuity documents inside that project's directory.
- Prefer relative asset paths where practical. Record dependencies and external asset locations in docs/structure.md.
- Keep global reusable skills and AI configuration under the shared AI foundation, not inside individual production projects.
- Do not assume a project is the current one merely because it is open in the editor or Blender.

## 2. Required project-level AGENTS.md

Every Blender project directory MUST contain its own AGENTS.md.

That project-level file must:

1. Identify the project, its purpose, its deliverables and project-specific constraints.
2. Explicitly require compliance with this shared Blender workspace instruction file.
3. Point to the installed build-continuity skill and its Blender references.
4. Define any project-specific safety boundaries, asset restrictions, naming conventions or approval requirements.
5. Avoid copying and maintaining a second, conflicting version of the general Blender rules.

Do not assume the agent automatically inherits parent-directory instructions. Explicitly open and read the shared Blender AGENTS.md and the project's own AGENTS.md. If the shared file is not physically present at the expected path, locate the canonical copy or report the missing instruction; do not fabricate its contents.

When initializing a new Blender project, create its project-level AGENTS.md during Phase 0.

## 3. Mandatory fresh-state review and human approval

This section applies EVERY time an agent receives a request such as "proceed", "continue", "resume", "take over", or "read this and proceed" — including when the agent is returning to its own earlier conversation.

The request triggers a review. It does NOT authorize implementation before the user has reviewed and approved the proposed next action.

### Required read-only review

Before any project mutation:

1. Confirm the actual project root with the filesystem and resolve its real path. Do not infer it from chat history.
2. Read the applicable global/project instructions, this shared Blender instruction file, the project's AGENTS.md, the build-continuity SKILL.md, and both required Blender references.
3. Freshly read from the current project directory:
   - docs/tasks.md
   - docs/handoff.md
   - relevant sections of docs/plan.md and docs/structure.md
   - docs/testing/test-plan.md
   - pending entries in docs/testing/user-tests.md
   - recent entries in docs/testing/test-log.md
4. Use direct current filesystem reads or the authoritative connected workspace source. Do not rely on prior conversation messages, model memory, cached excerpts, previous tool outputs, or an agent's earlier summary as substitutes.
5. Verify file identity and freshness using paths, modification times and, where practical, hashes or the current Git revision. Read the actual contents after checking metadata; timestamps alone do not prove correctness.
6. Inspect the intended live Blender session with read-only MCP tools. Confirm that it is the project scene, not an unrelated startup scene or another Blender instance.
7. Reconcile the documentation, test evidence, on-disk .blend files and live scene. The documents determine intended scope and next task; the live scene and files independently verify actual progress.

### Mandatory resume review report

Before implementation, present the user with:

- Verified project root and current project file.
- Which instruction files, skill and references were actually read, with source paths.
- Current phase and task according to the freshly read project documents.
- Completed, unfinished and blocked tasks.
- Latest agent test results and pending human tests.
- Live Blender session, scene, active file and relevant unsaved-state information where available.
- Current mutation owner and whether ownership was released.
- Any discrepancy between documentation, disk files and live scene.
- The exact next task proposed, why it is next, and the intended files/objects/settings to be changed.

End with:

STATUS: AWAITING HUMAN APPROVAL

Do not create, modify, delete, move, save, export, render, bake, apply modifiers, change render settings, acquire mutation ownership, or advance project records as part of implementation before the user approves the proposed action. Read-only inspection and presentation of the review are allowed.

The user's instruction "read this and proceed" is NOT approval to skip this checkpoint. Wait for clear approval such as "Approved, proceed." Approval applies only to the scope presented. If the intended action or its consequences change materially, present the revised proposal and obtain approval again.

If any required instruction or project record cannot be freshly accessed, or if state cannot be reconciled, report BLOCKED and explain the specific missing evidence. Do not guess or continue from conversational memory.

### After approval

1. Refresh any state that may have changed since the review.
2. Confirm that the intended project and scene are still open.
3. Acquire exclusive mutation ownership using the project's handoff protocol.
4. Update task and handoff records when work starts.
5. Perform only the approved task and scope.
6. Run the linked tests and record actual evidence.
7. Update tasks, test records and handoff; release ownership before another agent takes over.

## 4. Project continuity and testing

Every multi-session Blender project MUST use the build-continuity skill's four core documents:

- docs/plan.md
- docs/structure.md
- docs/tasks.md
- docs/handoff.md

It MUST also maintain:

- docs/testing/test-plan.md
- docs/testing/test-log.md
- docs/testing/user-tests.md

Follow the templates shipped with the skill. The plan defines phases and acceptance criteria. Tasks track work. Handoff identifies the verified state and next action. Test-plan defines tests, test-log records actual executions, and user-tests queues human actions. Do not create competing files such as a second BUILD-STATE.md, CURRENT.md or separate test ledger unless the user explicitly approves a project-specific reason.

Every phase must identify its required test IDs. A phase is not complete while a required test is failed, blocked, not run, or awaiting required human acceptance.

## 5. One mutating agent at a time

The Blender scene, running Blender process, project files and output paths are shared mutable resources.

- Only one named agent may perform scene mutations, save .blend files, change render settings, render deliverables, bake, export or modify shared production assets at a time.
- Other agents may perform safe read-only inspection, but must not disrupt an active owner.
- Record owner, target project and scene, task ID, start time and ownership status in docs/handoff.md.
- Before taking ownership, verify that the previous owner released it. If the previous agent stopped unexpectedly, obtain the user's authorisation for stale-owner recovery.
- A handoff document is a coordination record, not a technical mutex. If concurrent processes are possible, use an actual lock/lease or explicit user coordination.
- Never let two connected AI agents edit the same Blender scene simultaneously.

## 6. Blender environment and MCP security

On the user's current workstation, the expected launcher is:

/home/derrickm/.local/bin/blender

The installed version and actual executable must be verified at the start of a project; do not assume a version from this reference. Use the user's configured Blender launcher so its working graphics backend and environment settings are retained.

Blender MCP normally listens on 127.0.0.1:9876 on this workstation. Confirm the actual address and port instead of assuming them.

Security rules:

- Keep the MCP socket bound to loopback only. Never expose it to the LAN or internet.
- Keep telemetry disabled as configured by the user unless the user explicitly changes that requirement.
- Treat execute_blender_code as arbitrary Python execution inside Blender and therefore mutation-capable and potentially destructive.
- Prefer dedicated read-only inspection tools. If execute_blender_code is essential for inspection, inspect the script first and ensure it makes no changes.
- Do not grant unattended destructive permissions merely to make handoffs easier.

## 7. Scene, file and asset safety

- Inspect the current scene and file path before any operation.
- Never overwrite the only known-good .blend file during experiments, recovery or broad changes.
- Use versioned working files or backups for significant or destructive operations.
- Track in-memory scene state separately from on-disk saved state. Never claim the latest scene is saved without verifying the file.
- Do not delete objects, apply modifiers, pack/unpack assets, bake, overwrite, export or alter production settings unless the approved task includes that operation.
- Record the names of objects, collections, materials, rigs, actions, cameras and lights changed.
- Use documented output folders and stable file names. Keep previews and temporary renders separate from final deliverables.
- Record missing external textures, fonts, linked libraries, caches and other dependencies.
- Preserve source assets and document any derived or modified versions.

## 8. Testing and visual acceptance

Read and apply the skill's Blender Testing Specification for relevant test methods. Select tests appropriate to the actual deliverable; do not run an expensive full render merely as a connectivity test.

Agents can verify structural properties, topology, transforms, modifiers, materials, UVs, animation data, cameras, lights, render settings, output metadata, file integrity and controlled render smoke tests when tools permit.

Human tests are required when the result depends on playback, subjective visual quality, artistic or domain accuracy, actual end-user interaction, target hardware, external applications or explicit approval.

- Put pending human actions in docs/testing/user-tests.md.
- Keep them WAITING_FOR_USER until the user reports the result.
- Record reported outcomes in test-log.md as USER_REPORTED or EVIDENCE_REVIEWED.
- Never claim human approval on the user's behalf.
- A successful MCP call, script run, saved file or render does not by itself prove that the deliverable is correct.

## 9. Handoff requirements

Before an agent stops, hits a likely rate limit, or transfers work:

1. Update docs/tasks.md with the real task status.
2. Append actual test executions to docs/testing/test-log.md.
3. Update pending human actions in docs/testing/user-tests.md.
4. Rewrite docs/handoff.md with the current verified state, including:
   - project root and current .blend path;
   - whether the live scene has unsaved changes;
   - Blender process/session, version and scene name;
   - active agent and whether mutation ownership is released;
   - last verified object/collection/material/animation/render state;
   - output files saved or exported and their paths;
   - passed, failed, blocked and unrun tests;
   - pending human tests;
   - one exact next action.
5. Release scene ownership explicitly.

An incoming agent must independently perform the fresh-state review. It must not assume that the previous agent's chat, summary or tool history is available or authoritative.

## 10. Project scope and user approval

- Follow the approved project plan and the user's current instructions.
- Do not add features, change artistic direction, reorganise the project, upgrade Blender or dependencies, or modify unrelated projects without approval.
- Before broad or irreversible asset changes, explain the target and expected effect.
- If a task discovers a materially different requirement, stop and present a revised proposal.
- Mark unknown paths, versions, capabilities and test results as UNVERIFIED rather than guessing.

These instructions apply to every Blender project beneath the canonical workspace. A project-level AGENTS.md adds project-specific constraints; it does not weaken or replace these shared requirements.

# Blender Testing Specification

This reference extends the general build-continuity skill with technical test methods for Blender projects, including work performed through the MCP for Blender add-on.

For every Blender project, read this file together with [blender-project-agents.md](blender-project-agents.md) in full. The companion blender-project-agents.md is the canonical shared Blender workspace AGENTS.md and defines workspace rules, the mandatory read-only resume review, human approval before implementation, single-agent ownership, file safety and handoff procedures. This file defines the Blender-specific technical tests and evidence methods. Neither reference replaces the actual global/workspace/project AGENTS.md files; read those as well.

The goal is to let any authorised agent inspect the same project, verify what has actually been done, and safely continue after a handoff — without treating a successful tool call as proof that the finished 3D work is correct. The fresh-state review and human approval gate must be completed before any project mutation, even when an agent resumes its own earlier conversation.

## 1. Operating model and safety

### One mutating agent at a time

All connected agents can reach the same Blender session and scene. Treat the scene as a shared mutable resource:

- One named agent owns scene mutations, saves, exports and render-setting changes at a time.
- Other agents may perform read-only inspection when it will not disrupt the owner.
- Before editing, identify the active task and agent ownership in docs/handoff.md or the project's designated ownership record.
- Before taking over, confirm the previous owner released the scene, or obtain the user's authorisation to recover a stale handoff.
- Do not run simultaneous scene modifications merely because multiple MCP clients are connected.

This is an operational coordination rule. A handoff document is not a technical lock. If agents can run concurrently, use an actual lock/lease or explicit human coordination.

### Preserve the source project

- Never overwrite the only known-good .blend file during experiments, tests, or recovery.
- Use a versioned working copy or backup before destructive or broad changes.
- Do not save, pack, unlink, delete, apply modifiers, bake, or export unless the current task authorises that operation.
- Prefer read-only inspection for tests. A test that changes scene state must document what it changes and restore it, or work on a disposable copy.
- Render tests must use a temporary output path and should use a copy of the project when changing render settings.
- Do not expose the Blender MCP socket beyond loopback. The expected local address is 127.0.0.1 and the configured port is normally 9876; confirm the actual port rather than assuming it.
- The execute_blender_code tool can execute arbitrary Python inside Blender. Treat it as a powerful mutation-capable tool. Use it only when needed, keep inspection scripts read-only, and obtain the approval required by the project before mutations.

## 2. Test layers

Choose tests that match the deliverable and risk. A simple static model does not need animation tests; an animated character does. A still render does not need export-to-game-engine tests unless export is in scope.

### A. MCP and environment preflight

An agent can verify:

- The expected Blender process/session is available.
- The Blender MCP add-on is enabled and its server is listening on the expected loopback address/port.
- The MCP client can discover and call the required Blender tools.
- get_scene_info returns a real scene name, object count, active object, selection and object information.
- The returned scene corresponds to the intended project, not another open Blender session or an unrelated startup scene.
- The relevant Blender version and add-on/MCP versions are recorded where available.

A successful get_scene_info call proves connectivity and access to the reported scene. It does not prove that the scene is visually correct, saved to disk, or ready for delivery.

Useful methods include the MCP get_scene_info tool, the add-on status tool when available, and a local socket/process check when the agent has terminal access. Do not assume every client exposes the same management UI.

### B. Scene structure and object integrity

Depending on the specification, agents can inspect and test:

- Required scenes, view layers, collections and object names/types.
- Object count and unexpected or missing objects.
- Object transforms: location, rotation, scale, dimensions and world-space bounds.
- Parent/child hierarchy, collection membership, visibility and renderability.
- Active camera, camera type, focal length and framing parameters.
- Object origins and expected placement relative to a ground plane or reference.
- Modifier presence, order, enabled states and important settings.
- Constraints, targets and evaluated transforms.
- Mesh vertex/edge/polygon counts, connected components, loose vertices/edges, boundary edges, non-manifold edges, degenerate faces, duplicate geometry, normals and expected topology.
- Required vertex groups, weights, shape keys and mesh-to-rig relationships.
- Required object names and naming conventions.

Record the exact criteria. For example, "mesh is valid" is too vague; specify whether the intended result is manifold, whether boundary edges are allowed, and which components are expected.

### C. Materials, UVs and textures

Agents can inspect:

- Material slots and whether required objects have the intended materials assigned.
- Node-tree node types, links, active outputs and relevant shader input values.
- Image texture references, colour spaces and whether referenced files exist.
- Packed versus external assets and missing file paths.
- UV map existence, names, active map and basic UV bounds/overlap checks when appropriate.
- Whether texture resolution and format meet the specification.

Numeric or structural checks cannot establish that a material looks attractive or that a texture is artistically appropriate. Those require visual review.

### D. Rigging and animation

For rigs or animation, agents can check:

- Armature and bone names, hierarchy, rest transforms and required deform bones.
- Vertex groups and weight integrity; unweighted vertices and unused deform groups.
- Constraints and their targets.
- Actions, keyframe counts, frame ranges, NLA tracks and animation bindings.
- Required poses or transforms at named frames.
- Whether expected animated properties change across a sampled frame range.
- Whether the scene evaluates without obvious dependency or driver errors.

A check that keyframes exist does not prove that motion is smooth, expressive, or mechanically/biologically plausible. Review representative frames and playback.

### E. Lighting, cameras and render configuration

Agents can verify:

- Active camera and whether it is usable for the intended shot.
- Light types, positions, energy, colour and expected light counts.
- Render engine, resolution, percentage, aspect ratio, frame range and frame rate.
- Sampling, denoising, transparency, colour management, world/background and output settings.
- Output format, bit depth and alpha settings where required.
- Output directory and file naming conventions.

A technical settings check does not prove that lighting, exposure, composition or colour are visually successful.

### F. File integrity and delivery outputs

Where file-system access is available, agents can test:

- The intended .blend path exists and is non-empty.
- The file's modification time, size and optionally checksum identify the version being tested.
- The file opens in a separate Blender process using a disposable copy or read-only validation path.
- Linked libraries, fonts, textures, caches and other external dependencies resolve.
- Expected exports/renders exist, are non-empty and have the required file type, dimensions, duration or metadata.
- The deliverable folder contains the expected files and no accidental temporary output.

Do not infer that the latest in-memory scene is saved. Record separately whether the current scene has unsaved changes and which on-disk file was verified.

### G. Render smoke tests and technical image checks

When a render is part of the deliverable and resources permit, an agent may:

1. Use a disposable copy of the approved .blend file.
2. Set a deliberately small test resolution/sample count only on that copy.
3. Render a specified frame to a temporary output folder.
4. Confirm the render completed, the output exists, its dimensions and format are correct, and it is not trivially empty or uniformly blank.
5. Record the tested frame, render engine, settings, duration, output and any warnings.

A successful smoke render proves only that the test frame rendered under the recorded settings. It does not prove final render quality, correct animation over the whole sequence, absence of subtle artefacts, or aesthetic acceptance. Full renders can be expensive; do not launch them without checking scope and user authorisation.

### H. Visual inspection

When the MCP provides look or viewport screenshot capability, an agent can inspect the current visible scene and report observable issues such as clipping, missing objects, obvious intersections, framing, missing textures, or render discrepancies.

Record which scene, camera/view, frame and image were inspected. A screenshot is a sample of one view at one time; it is not proof that all views, frames, materials or exports are correct.

Use a human visual test for final judgement of composition, aesthetics, accuracy, readability, motion quality and overall approval whenever these matter to the deliverable.

## 3. Human-only and human-approval tests

Create entries in docs/testing/user-tests.md whenever an outcome depends on direct human action, subjective judgement, physical hardware, an external application, or explicit acceptance.

Common Blender human tests include:

- Inspecting a model from required views and judging its overall form, proportions and visual quality.
- Checking composition, focal hierarchy, lighting, shadows, colour, realism and visual consistency.
- Reviewing scientific, educational, anatomical, cultural or other domain-specific accuracy where expert judgement is required.
- Playing an animation in Blender and judging timing, smoothness, deformation, readability and whether the intended action is understandable.
- Interacting with custom controls, add-ons, UI panels or a workflow as an end user.
- Opening an exported file in the target application or on the target device.
- Checking actual performance on the user's GPU/workstation or other target hardware.
- Approving the final render, animation, model or packaged project.

The agent should prepare exact steps, expected outcomes, representative views/frames, and what to report. Keep the entry WAITING_FOR_USER until the user provides a result. Record whether the outcome is user-reported or whether the agent reviewed supplied evidence. Never describe a human-only test as agent-verified.

Agents may assist with image analysis and quantitative checks, but do not silently replace required human judgement with an AI opinion.

## 4. Linking Blender tests to project phases

Use stable phase-linked IDs such as P01-T001 and group them in docs/testing/test-plan.md. Examples:

| Test ID | Test | Executor | Typical phase |
|---|---|---|---|
| P01-T001 | Blender/MCP preflight and intended-scene identity | Agent | Setup |
| P01-T002 | Required collections, objects and transforms | Agent | Blockout |
| P02-T001 | Mesh topology and modifier checks | Agent | Modelling |
| P03-T001 | Material assignments, node links and texture paths | Agent | Materials |
| P04-T001 | Rig, weights and animation data checks | Agent | Rigging/animation |
| P05-T001 | Camera, lighting and render-settings checks | Agent | Look development |
| P05-T002 | Low-cost render smoke test | Agent | Look development |
| P05-T003 | Composition, visual quality and final approval | Human or joint | Acceptance |
| P06-T001 | Reopen and validate final deliverable and dependencies | Agent | Delivery |
| P06-T002 | Open/export/play the deliverable in the target application | Human | Delivery |

These are examples, not a compulsory checklist. Select and define only relevant tests. Record each required test ID in the matching phase of plan.md and as a test task in tasks.md.

## 5. Test log requirements

For each execution, append a new entry to docs/testing/test-log.md containing:

- Test ID and unique run ID.
- Date/time and timezone.
- Phase and task.
- Executing agent or human; identify the result as agent-observed, user-reported, or evidence-reviewed.
- Blender version, add-on/MCP version and relevant client/tool version when available.
- .blend file identity (path, version, modification time or checksum as appropriate) and active scene.
- Tool/command/script and relevant inputs; include or reference the read-only test script when useful.
- Expected and actual result.
- Status (PASS, FAIL, BLOCKED, NOT_RUN, NOT_APPLICABLE, or WAITING_FOR_USER).
- Evidence path/reference and any corrective action.

Do not include API keys, credentials, private user data, or unnecessary chat transcripts in test records.

## 6. Handoff requirements specific to Blender

In addition to the general handoff fields, docs/handoff.md must identify:

- Current .blend file path and whether the scene has unsaved changes.
- Blender process/session and scene name; record version and active view/frame where relevant.
- Active agent owner and whether mutation ownership has been released.
- Objects, collections, materials, rigs, actions, cameras, lights or outputs currently being changed.
- Last verified live-scene state and the test-log entry that proves it.
- Whether output files were saved/exported and their paths.
- Required tests passed, failed, blocked or not run.
- Human tests awaiting the user's action.
- One exact next action that a replacement agent can perform safely.

After a rate limit, crash or abrupt session end, the next agent must compare the handoff to the actual running Blender scene and on-disk .blend file before repeating any operation. If state is ambiguous, inspect first and ask before a destructive recovery.

## 7. Minimum acceptance rule

A Blender phase is complete only when:

1. Its specified scene/file changes exist.
2. All required agent-run structural and technical tests pass.
3. Required human-only tests have a recorded human pass, or have been explicitly waived/not applicable with a reason accepted by the user.
4. The relevant .blend and output save state is known.
5. Test evidence and the next handoff state are recorded.

A connected MCP server, successful tool invocation, successful script execution, or successful render by itself is never sufficient proof that the Blender deliverable is complete.

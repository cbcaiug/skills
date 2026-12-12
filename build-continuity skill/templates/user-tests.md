# User Tests

This file is the queue of tests that require a human to act, inspect, judge, or approve something that an agent cannot reliably verify alone.

It is not the general test catalogue and it is not the execution history. Define each test in test-plan.md. Record each actual result in test-log.md. Keep this file as the actionable human-test queue and update it when the user reports an outcome.

An agent may prepare the test, explain the steps, and review evidence the user supplies. An agent must not mark a human test as passed before the human performs it and reports the result.

## Pending user tests

If there are no human-only tests, write: "No human-only tests are currently required for this project" and explain why. Do not leave this section ambiguous or omit the file.

### [P01-T002] [Human test name]

- **Phase/task:**
- **Why human involvement is required:**
- **When to perform:** [Before phase acceptance / before release / after a specific build]
- **Human tester:** [User / named role]
- **Status:** WAITING_FOR_USER
- **Required starting state:** [Exact application, file, device, scene, account or environment]
- **Steps:**
  1. [Exact action and where to perform it.]
  2. [Exact next action.]
  3. [What to inspect, judge or approve.]
- **Expected result / acceptance criteria:** [Clear, observable outcome or explicit judgement requested.]
- **What to send back:** [Specific answer, screenshot, recording, file, measured result or approval.]
- **Evidence location/reference:** [To be completed after the user responds.]
- **User-reported actual result:** [Leave pending until the user responds.]
- **Date/time reported:**
- **Follow-up required from agent:** [Review evidence, update test log, reopen task, etc.]

## Completed or closed user tests

Move a test here only after the user has reported the result, it has been recorded in test-log.md, and the linked task/phase status has been updated. Preserve the original test ID.

### [P01-T002] [Human test name]

- **Status:** PASS / FAIL / BLOCKED / NOT_APPLICABLE
- **Outcome source:** USER_REPORTED / EVIDENCE_REVIEWED
- **User-reported result:**
- **Date/time:**
- **Test-log run ID:**
- **Evidence reference:**
- **Follow-up / defect / waiver:**

## User-test handling rules

- Keep instructions short, concrete, and reproducible. Avoid asking the user to repeat information already present in the project records.
- State the required application/file/device and any preconditions.
- Make the requested response unambiguous. For example: "Does the animation play without visible stutter? Reply PASS or FAIL and describe the frame/time if it fails."
- Do not ask the user to run a dangerous or destructive action without explaining its effect and obtaining the required approval.
- A screenshot may support visual review but does not prove playback, interaction, performance, or a physical-device condition unless it captures that specific result.
- When the user replies, preserve their reported outcome accurately. Distinguish user-reported results from evidence independently inspected by the agent.
- A failed or blocked human test stays visible; record the follow-up and create/update the linked task. Do not quietly remove it from the queue.
- A waiver or not-applicable decision must record the reason and user agreement when the test concerns user acceptance or a material safety/quality requirement.

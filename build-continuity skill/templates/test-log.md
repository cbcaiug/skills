# Test Log

This file is an append-only history of actual test executions. Do not delete failed runs, rewrite history, or change a failed result into a pass. Each rerun gets a new run ID and a new entry under the same test ID.

Keep this file focused on test execution. Development progress belongs in tasks.md; test definitions belong in test-plan.md; pending human actions belong in user-tests.md.

## Latest status snapshot

| Test ID | Latest run ID | Latest status | Date | Evidence |
|---|---|---|---|---|
| [P01-T001] | [RUN-001] | NOT_RUN | [date/time + timezone] | [path/reference] |

Update this snapshot when a test is rerun. The entries below remain the historical record.

## Append-only execution entries

Copy the following entry for each execution.

### [RUN-YYYYMMDD-HHMM-AGENT] — [P01-T001: Test name]

- **Date/time and timezone:**
- **Project phase/task:**
- **Test ID:**
- **Executor:** [Agent name / Human tester]
- **Evidence source:** AGENT_OBSERVED / USER_REPORTED / EVIDENCE_REVIEWED
- **Application/runtime versions:**
- **Project revision/file identity:** [commit, file path, version, modified time or checksum as appropriate]
- **Environment:** [OS, hardware/device, relevant settings; do not include secrets]
- **Method/tool/command:** [exact tool, command, script or manual procedure]
- **Preconditions confirmed:**
- **Expected result:**
- **Actual result:**
- **Status:** PASS / FAIL / BLOCKED / NOT_RUN / NOT_APPLICABLE / WAITING_FOR_USER
- **Evidence:** [relative path, artifact, screenshot, tool result reference, or user report]
- **Warnings / limitations:**
- **Failure / issue reference:**
- **Next action:**

---

## Example entry format (illustrative only; not a real test result)

### [RUN-YYYYMMDD-HHMM-AGENT] — [P01-T001: Example preflight]

- **Date/time and timezone:** [not recorded]
- **Project phase/task:** [P01 / task ID]
- **Test ID:** P01-T001
- **Executor:** [Agent name]
- **Evidence source:** AGENT_OBSERVED
- **Application/runtime versions:** [verified versions]
- **Project revision/file identity:** [verified target]
- **Environment:** [verified environment]
- **Method/tool/command:** [actual test method]
- **Preconditions confirmed:** [what was checked]
- **Expected result:** [defined expected result]
- **Actual result:** [observed result]
- **Status:** NOT_RUN
- **Evidence:** None
- **Warnings / limitations:** Template example; no test was executed.
- **Failure / issue reference:** None
- **Next action:** Execute the defined test.


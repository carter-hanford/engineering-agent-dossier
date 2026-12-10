# Test deletion receipt

An agent may delete a redundant or migrated test only if the commit message lists every deleted test next to the exact new test or golden script that proves the same behavior. One line pair per deleted test. No receipt, no deletion.

## Format

```text
<type>: <short summary of the migration>

Deleted: <OldTestFile.testName>
Replaced by: <NewTest.testName> (<golden or replay script path, if any>)

Deleted: <OldTestFile.testName>
Replaced by: <NewTest.testName>
```

## Example

```text
test: move scene state checks to core replay

Deleted: OldSlowSceneTests.testStateTransition
Replaced by: CoreReplayTest (scripts/state-day.replay.json) + UISeamTests.testRendersActiveState
```

## Rules

- Every `Deleted:` line has a matching `Replaced by:` line. "Covered elsewhere" doesn't count.
- The replacement already exists and passes in the same commit.
- The replacement proves the same behavior at a seam, not a copy of the old internals.

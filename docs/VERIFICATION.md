# Verification and release gates

Every change must state its evidence level:

- **Static review:** source inspected; no execution claimed.
- **Unit tested:** named automated tests executed and results recorded.
- **Integration tested:** connected components exercised together.
- **Godot editor tested:** plugin enabled in the target Godot version and editor logs checked.
- **Device tested:** tested on the actual target Android device and configuration.

A feature is not complete because files were created or a command returned success. Before merging a milestone: run relevant tests, inspect diffs, verify compatibility, test failure paths, check regressions, update docs, and report untested areas. Never fabricate a test result.

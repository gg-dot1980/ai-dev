# Claude Code workflow

- [CD01] Establish baseline and scope; inspect changed modules and existing test harnesses. For bugs, record a failing reproduction and verify it passes after correction.
- [CD02] For refactors, compare outputs or behavior; for acceptance gates, add a case that proves failure is blocked. Retain existing negative cases and compatibility.
- [CD03] Use the smallest coherent patch; run focused then required full tests. Verify exact candidate and distinguish real execution, simulation and untested scope.
- [CD04] Review the PR diff, base/head and dependencies; reconcile counts against machine evidence. Prepare only the authorized task branch and Draft PR; merge only with explicit specific user authorization under C11 and R05 after required checks and independent review.
- [CD05] Save resolved limitations, exact commit and next steps. Consult other profiles selectively, record transferable techniques without private project details.

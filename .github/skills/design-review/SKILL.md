---
name: design-review
description: |
  Designer Who Codes: visual audit then fixes with atomic commits and before/after screenshots. Useful for tightening shipped UI before launch.
triggers:
  - "design review"
  - "visual audit"
  - "before after"
  - "pre launch design check"
od:
  mode: design-system
  category: creative-direction
  upstream: "https://github.com/garrytan/gstack"
---

# design-review

Audit a running UI, fix the highest-impact visual issues, and verify the result.

## Workflow

1. Identify the page and user flow in scope. Start the project using its documented development command and use its existing browser or screenshot tooling; do not install new tools just for the audit.
2. Capture a baseline screenshot at a representative desktop size and, when the UI is responsive, a narrow mobile size. If browser capture is unavailable, inspect the rendered page using the project's existing preview method and state that screenshots could not be captured.
3. Inspect the page at both sizes for hierarchy, alignment, spacing, typography, color contrast, density, overflow, responsive behavior, and consistency with nearby screens or `DESIGN.md`. Exercise primary interactions and check the browser console and accessibility tree when available.
4. List specific findings by user impact. Fix only findings in scope, starting with the most visible or disruptive. Preserve existing behavior and design conventions; do not redesign unrelated screens.
5. Re-run the affected checks and capture screenshots at the same sizes. Compare before and after to confirm the issue is resolved and no new clipping, contrast, or layout regression was introduced. Summarize the fixes and any remaining limitations.

Keep changes focused and independently reviewable. Do not claim a visual check or screenshot comparison that could not be performed.

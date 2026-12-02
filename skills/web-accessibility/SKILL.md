---
name: web-accessibility
description: Review or verify accessibility in a website or web app. Use for keyboard and focus behavior, screen-reader semantics, forms, dialogs, contrast, reflow, or WCAG findings.
---

# Web accessibility

Identify where someone is blocked, explain how to reproduce it, and give the smallest fix with a clear acceptance check.

1. **Choose a real task.** Start from the requested page or component. Include the states needed to finish the task, such as opening a dialog, correcting a form error, or returning to the previous view.
2. **Check rendered behavior.** Use the keyboard and inspect focus and the accessibility tree. Use a screen reader when available and relevant. Automated checks can surface leads. Manually verify the behavior they flag. If there is no running app, mark findings as source-only and give reproduction steps. See the [review guide](references/review.md).
3. **Trace the blocker.** Identify the responsible element, style, or event. Prefer native controls and semantics where they fit. Preserve expected keyboard behavior and visual feedback. When implementing a requested fix, repeat the task and check neighboring states.
4. **Report the impact.** Lead with what users cannot do. Give the steps, expected and observed behavior, source location, fix, and retest. Cite a WCAG criterion when the evidence supports it. State which checks ran and avoid a conformance claim from a partial review.

Work read-only unless asked to implement. Use test data for flows that submit information or change state.

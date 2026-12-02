# Checking a web task

- **Keyboard and focus:** follow the whole task with Tab, Shift+Tab and the relevant control keys. Check focus order, visibility and destination after opening, closing, submitting or navigating. For a modal, check that focus stays inside during use and returns somewhere sensible after close.
- **Names and state:** compare visible labels with accessible names. Inspect role, name and state in the accessibility tree. When a screen reader is available, note which one and verify what it announces for changes relevant to the task.
- **Forms and feedback:** trigger an error and correct it. Check that the affected field and message are associated, and that a user can find the error and resume the task.
- **Visual use:** test the relevant states for contrast, zoom and narrow-layout reflow. Check focus styling and information communicated by color alone.

Describe the actual test conditions. An accessibility-tree check establishes semantics in that browser. A screen-reader check establishes what the tested combination announces. A clean automated scan can coexist with a blocked task.

[W3C Easy Checks](https://www.w3.org/WAI/test-evaluate/preliminary/) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

# HTML export

Save the current findings as a UTF-8 JSON object in a scratch location. Use the same verified content as the Markdown report.

- `title` and `scope`: required text. Include `current_state` and `focus` as text in new reports so readers can see what exists and why this workflow matters before the rankings.
- `findings`: array of up to five entries in ranked order, possibly empty. Each entry uses required text keys `title`, `observation`, and `next_test`. Include at least one `evidence` entry as plain text or an object with `text` and a verified HTTPS `url`. Use `status` to say what the evidence supports: `measure`, `verify` (default), `pilot`, or `ready`. Optional text fields are `action`, `owner`, `effort`, `metric`, `baseline`, `decision_rule`, `guardrail`, and `unknown`.
- `rejected`: optional array of short text explanations.

If nothing survives verification, use an empty findings array and explain what is missing in scope or rejected. Cite the source path and lines. Use a pinned link for public source when available. See [the sample data](../assets/sample-report.json).

Use a finding's optional `benefit` field to say who would benefit and what could improve if the action works. Describe it as an expected benefit until verified.

Run `python scripts/render_report.py INPUT.json OUTPUT.html` from the skill directory or use the absolute script path. The renderer uses the bundled layout and escapes report content. It creates a standalone file and refuses to overwrite an existing report. Check the generated output path before reporting it. If Python or the renderer is unavailable, return Markdown and state the blocker.

Use the requested location or `growth-intelligence-report.html` in the workspace root. Return the saved path.

---
name: web-performance
description: Find and verify bottlenecks in a website or web app. Use for slow page loads, sluggish interactions, layout shifts, or Core Web Vitals.
---

# Web performance

Give the reader the first fix worth trying, the evidence behind it, and a repeatable way to tell if it helped.

1. **Pick the slow step.** Identify the page or interaction and what users wait for. For a broad request, sample representative routes before choosing a focus. Check how the app is served or built so the measurement reflects the requested environment.
2. **Measure the real path.** Use available field data to identify affected users. Reproduce the step in a browser and use the network or performance trace to locate the cost. Record the conditions. If you can only inspect code, cite the likely cause and give the smallest way to measure it. Use the [measurement guide](references/measurement.md) when planning a comparison.
3. **Test the explanation.** Check whether the delay comes from the server, the network, or work in the browser. Prefer a change that removes work from the critical path. Rerun the same scenario after a requested fix and check the user flow still works.
4. **Report what to do.** Give the finding, evidence, first change and retest. Include measured values only when available. Say whether the evidence comes from real users, a controlled run, or source inspection. Rank multiple fixes only when their evidence warrants it.

Work read-only unless asked to implement. Avoid uploading private pages or traces to external services without permission.

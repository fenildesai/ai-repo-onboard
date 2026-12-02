# Measuring the slowdown

- **Load:** use a navigation trace to find the request, asset or render work that delays meaningful content. For Largest Contentful Paint, identify the actual element before suggesting preload or image changes.
- **Interaction:** repeat the exact click, input, or key press and inspect input delay, handler work and the time until the next paint. Treat an individual interaction measurement as a lab observation. Report field INP only when field data supports it.
- **Layout shift:** identify the elements that move and the code or resource that caused the movement. Include post-load interactions when relevant.

Compare like with like. Record the route, build, browser, device or emulation, network, cache state and relevant data. Repeat under matched conditions and report the spread if results vary. For before-and-after, isolate the change being tested. Keep lab runs and field percentiles distinct.

In a source-only review, follow the actual route or component through its data and rendering dependencies. An unused bundle, a development build, or a theoretically expensive API call is insufficient evidence of what users experience.

[Core Web Vitals and field measurement](https://web.dev/articles/vitals)

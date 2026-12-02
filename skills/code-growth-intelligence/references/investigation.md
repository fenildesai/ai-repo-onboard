# Investigation

## When only code is available

- **Small app:** find the route or command table. Trace its handler and result. Look for a caller before describing a helper as available to the user.
- **Legacy app:** check project and deployment inclusion. For Web Forms, follow the page directive into its code-behind and read the event or display bindings. For jobs, find the schedule or registration. Trace the actor's access check into the query or service. Compare staff and self-service paths where relevant.
- **Uncertain wiring:** check alternate entry points, flags and hosting configuration. Record why a path appears active in source and what would prove it runs in deployment. Treat archived code and TODOs as leads. Keep demand, production usage and historical decisions unknown unless you have evidence.

Choose one concrete workflow and report the scope.

## Search from the product inwards

For an open-ended request, sample a few different places where work starts or fails. Look at the real screen or command, its handler, and what it saves or shows. Search using names found in the project: route names, status values, handler calls, flags, and events. A search hit is a lead. Open its caller and the conditions for reaching it.

Write down enough to choose a focus: who is doing the work, the step where friction is visible, and what the application can already reuse. Compare the available evidence and likely user benefit. Go deeper where either the opportunity or the reason to drop it can be verified. If the evidence is thin across all paths, report a targeted check to resolve it. See [growth lenses](growth-lenses.md) for possible outcomes when the objective is unclear.

Identify the user, beneficiary, payer where applicable, and who owns the proposed change. Distinguish core behavior from extension behavior and generated applications. Look for reuse before proposing new code. If evidence conflicts, report the conflict and what would resolve it.

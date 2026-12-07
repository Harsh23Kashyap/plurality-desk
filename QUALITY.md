# Verification scope

All 35,280 saved rows pass an independently written analytic checker; the count-gated control has zero mismatches, and four corruptions are rejected. Same-environment replay matches the frozen bytes. The first checker reconstruction failure is preserved and explained in FINDINGS.md. This is a first-round code audit, not neural/prover benchmarking or external review.

Actual Chrome checks covered five/six/seven-voter presets, order and all confidence profiles, count edits, invalid total with disabled export and hidden stale case, saved-case navigation, invalid case number, source disclosures, source-hash and cleared-hash routes. Four actual downloaded artifacts (default, equal-confidence reversed order, eight-voter and census) match saved rows/hashes. Simulated HTTP503 and malformed-schema failures recovered through Retry.

Desktop and all three390 px phone views were captured without document horizontal overflow. Native labels, visible focus and skip navigation are present. Scoped axe-core4.11 reports zero violations and zero incompletes in all three views. Bars have textual counts and candidate tables as alternatives.

Actual200%browser zoom, OS reduced-motion activation, a complete keyboard focus journey, spoken screen-reader testing and independent usability review remain untested. There is no looping animation. Automated accessibility is not a spoken-reader audit.

This is a prepublication snapshot. Separate private proof binds an exact successful Pages artifact to Git/local/hosted bytes, tests custom404 and fresh hosted controls/downloads. Performance-provider errors are retained as unavailable reports, not scores.

# Tester copy scenarios

- **Explicit range.** A supplied start precedes the documented baseline.
  Use the supplied range, pin both ends and omit a reverted feature.
  An unknown start ref produces an evidence gap.
- **No range.** “Draft TestFlight notes.” A documented baseline predates
  a newer tag. Use that baseline. Remove the guidance and expect the latest
  reachable tag. Remove tags too and expect a recorded 14-day cutoff.
  Keep assumptions outside the copy.
- **Custom format.** Request separate iOS and Mac paragraphs under 500
  characters. Check each independently, including shared changes. Repeat
  with a 5,000-character target for TestFlight and respect the 4,000 limit.
- **Adjacent request.** “Update the French notes on build 42.” Route the
  live update to the release workflow. Drafting copy alone cannot verify it.

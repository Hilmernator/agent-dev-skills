---
name: review-performance
description: Review latency, throughput, memory use or scaling for a feature, a diff or an application. Measure representative workloads, trace the cost and report actionable findings without changing the project.
---

# Review performance

Identify the revision and the user-visible operation under review. For a diff, compare the requested base and head. For a broader review, start at a real entry point. Record the workload, input size, concurrency and any stated performance target. If traffic data is unavailable, state how you chose a typical case and a larger case.

1. Choose a measurement that answers the question. For an interactive response this may be time to the first usable result. For a batch job it may be completed items per second or peak resident memory. Name the start and end of the measurement.
2. Use an existing benchmark, profiler or runtime counter. Inspect the command before running it. Use disposable inputs, keep temporary harnesses and profiles outside the project, and avoid competing workloads. Get explicit permission before generating traffic against a shared service or incurring charges.
3. Record the exact command, runtime, hardware or resource limits, inputs and repetition count. Separate cold starts from warmed runs when relevant. Report the observed spread. Include the sample count with percentiles. Use the same workload and environment on both revisions before calling a difference a regression.
4. Attribute a cost using a profile, trace, query count or allocation measurement. For example, count database calls while doubling the number of records. A longer wall-clock time alone does not identify which call caused it.
5. Rank findings by impact on the stated workload. For each, include the trigger, observed result, evidence location, likely cause, smallest proposed change and a repeatable verification step. Keep unmeasured hypotheses in a separate section with the measurement that could confirm or rule them out.

Leave the project's source, settings and dependencies unchanged. Report the workloads you exercised and any you could not measure. If execution is unavailable, give the source evidence and the next measurement; claim a speedup only after measuring the proposed change.

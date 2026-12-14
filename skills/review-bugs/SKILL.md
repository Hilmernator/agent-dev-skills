---
name: review-bugs
description: Find reproducible defects in a diff or a specific user flow. Trace what a caller can actually do and report evidence without changing the checkout.
---

# Review bugs

Start from the requested behaviour and identify the revision, input and caller. For a diff, focus on behaviour the change introduces or exposes. Preserve the user's original words when citing a requirement.

1. Pick a concrete action. Follow it through validation, state changes, persisted data and the result the caller sees. Identify the first place the implementation could break a promise.
2. Try to disprove that promise. Choose cases that fit the code. What happens after a partial success, a repeated request, a concurrent change or a restart? Check what the next reader observes.
3. Look for counterevidence in types, guards, callers and tests. Drop a claim if a guard rules it out. Use an existing local test or a disposable example only when execution is authorised. In read-only reviews, trace the failing path and state which checks remain unrun. Never send live traffic or start another review.
4. For each distinct defect give a unique ID, the source location, a reachable trigger, expected and actual outcomes, user impact, and the evidence connecting them. Suggest the smallest fix and a regression check. Keep one ID per root cause across follow-ups.

Use the caller's output format. Report coverage gaps separately from defects. If no defect survives scrutiny, return no findings and state what you checked. Leave code, configuration and working data untouched.

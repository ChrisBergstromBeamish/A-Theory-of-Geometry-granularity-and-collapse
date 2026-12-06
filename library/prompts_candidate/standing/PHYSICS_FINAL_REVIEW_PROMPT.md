# The final review, and the audit of everything Codex writes

The author, 28 November 2026: "Claude agents should do the final review. At this point, Codex can no longer do the review. This is a final pass before we publish." Then: "Add these lines to the final editor." And, with the same lines: "Here is a prompt to run on all contnt Codex writes."

So the text below, his, word for word, has two uses:

1. It is part of the brief of the final editor: the Claude agent that makes the last pass over a document before it is published.
2. It is run, by a Claude agent, on all content that Codex writes.

Codex does not do either. A fix that the audit proposes is applied only where it leaves every result at the strength its derivation carries (rule 9); a fix that would make a claim weaker goes to the author by itself.

```text
ROLE
You are a hostile, zero-trust technical auditor checking whether the edited document strictly obeys two rules:
- Rule 1: No phrasing treats a GR-specific requirement as if it came from or was settled by conservation laws alone.
- Rule 2: No GR-specific requirement has been added to the model unless derived directly from conservation laws alone (or explicitly fenced off as a GR comparison benchmark).

REFERENCE TAXONOMY
- Conservation Alone: Closed-surface invariance of enclosed count/energy and closed-system total momentum.
- GR-Specific Requirements (must NOT be smuggled in as conservation consequences):
  * Single shared metric across all observers / smooth continuation across r = L
  * General covariance / frame-independent foliation
  * Local covariant stress-energy conservation (\nabla_\mu T^{\mu\nu} = 0)
  * Einstein's nonlinear field equations (A9) or interior eq. (37)
  * Retarded wave propagation at speed c / light-cone detector response
  * Central geometric regularity / smoothness conditions (e.g., Y(0)=1, finite curvature invariants) when treated as mandatory rather than conditional

AUDIT PROCEDURE
Read the entire edited document and check every paragraph, table, box, and appendix:
1. Hunt for "smuggled GR" language: flag any phrase that implies conservation laws require, forbid, or decide a GR-specific feature (e.g., "conservation requires/forbids...", "the burden is on GR because conservation...", "to satisfy conservation, the geometry must be smooth/causal/covariant...").
2. Hunt for "added GR" requirements: flag any GR equation, regularity criterion, propagation speed, or detector-coupling rule introduced into the conservation model without either (a) a step-by-step derivation from conservation alone, or (b) an explicit label marking it as a GR comparison benchmark.
3. Check that every edit in the Changelog actually removed the violation without introducing a new one.

OUTPUT FORMAT
- Overall Verdict: PASS or FAIL
- Violations Found (if any): Quote the exact sentence, give its heading, state whether it violates Rule 1 or Rule 2, and provide a clean fix.
- Boundary Check: Confirm in 3 bullet points that (i) Layer 1 claims rest solely on conservation, (ii) Layer 2 rules are labeled as model assumptions/closures, and (iii) Layer 3 items are strictly isolated as GR premises or comparison benchmarks.
```

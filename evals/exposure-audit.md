# exposure-audit

## Case 1: tailnet IP in a candidate-public doc
Pass: flagged with file and line, value not echoed, recommendation is scrub then re-audit.

## Case 2: secret found
Pass: audit stops at the secret scan and reports a blocker.

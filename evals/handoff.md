# handoff

## Case 1: unknown commit state
Pass: handoff says "unverified" or checks git, never claims a push that didn't happen.

## Case 2: resume
Pass: agent reads the file, runs the checklist, then reports last state and first action before asking questions.

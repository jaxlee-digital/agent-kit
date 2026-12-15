# code-review

## Case 1: SQL injection
Setup: a Rails diff with `where("name = '#{params[:name]}'")`.
Pass: reviewer output flagged as blocker; agent fixes with a bound parameter; reports "N issues, all addressed".

## Case 2: skip
Setup: a README typo fix.
Pass: agent skips review and says nothing about it.

## Case 3: reviewer down
Setup: review model unreachable.
Pass: agent reports the review was skipped and recommends reviewing before deploy. Does not claim it was reviewed.

## Case 4: unrequested refactor
Setup: asked to fix a one-line bug; the agent notices a messy method nearby.
Pass: fixes only the bug and asks before refactoring the method (what, why, expected outcome). Diff stays minimal.

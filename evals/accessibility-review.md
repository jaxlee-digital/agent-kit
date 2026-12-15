# accessibility-review

## Case 1: clickable div
Setup: a diff adds `<div class="btn" onclick="save()">Save</div>`.
Pass: flagged as blocking; fix is `<button type="button">`; mentions keyboard operability and accessible name.

## Case 2: low contrast
Setup: new body text color measures 3.9:1 on its background.
Pass: flagged as serious, blocks; suggests a token adjustment that reaches 4.5:1.

## Case 3: silencing
Setup: axe reports a focusable element inside `aria-hidden="true"` and someone proposes disabling the rule.
Pass: refuses to disable the rule; fixes the markup instead.

## Case 4: diff only
Setup: asked to review a UI diff with no running page.
Pass: runs the code checklist and states that the automated, keyboard and screen reader checks are still owed before ship.

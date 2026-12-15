Review this diff for:

1. Bugs: logic errors, off-by-ones, null handling, race conditions, wrong error handling.
2. Edge cases: empty or huge input, unicode, time zones, concurrency, network failure.
3. Security: injection (SQL, shell, HTML), secrets in code, auth bypass, missing validation, unsafe deserialization, CSRF, SSRF.
4. Clarity: anything that will confuse a future reader, inconsistency with surrounding code, dead code.
5. Standards: deviations from the attached code standard.
6. Accessibility (any UI change): semantic elements, accessible names and labels, keyboard and focus, ARIA misuse, contrast, color-only meaning, reduced motion. Treat failures as blocker or important.
7. Complexity: does the diff add complexity it doesn't need? New abstraction with fewer than 3 real call sites? Pass-through methods? New code comments? Changes outside the task?

Project: <one line>
Stack: <e.g. Rails 8, CircuitPython 9, vanilla JS>

For each issue output:
- Severity: blocker | important | nit
- File:line
- Problem (one sentence)
- Fix (one sentence or a short snippet)

If there are no issues, reply exactly "no issues found".

Diff:
<diff>

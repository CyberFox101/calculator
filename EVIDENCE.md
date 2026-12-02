# Coursework Evidence

## 1. Starting point and Git review

- Starting commit: 0f31b4c00053a537a89002e42937d8bd0e8b1318

- I have re-used multiple files such as calculator.py, test_calculator.py and 
ci.yml, as well as many of the logic functions in previous lab files.

- Feature branch and PR: [coursework, URL: 
https://github.com/CyberFox101/calculator/compare/coursework?expand=1 and 
PR Path (Screenshot): evidence/PullRequestStartPoint.pdf] - This pull request
is from stage 6 within the appendix

- Self-review: Overall within this section i have cleaned by git and staging
area and fully reviewed the requirements and planned the tests and how to
implement them as well as fully reviewing how to operate and go through git. 
Moreover, i have also reviewed where the calculator and project is developed
so far to understand what is required.

## 2. Test failure, diagnosis and fix

- Requirement and retained test: [R1, test_batch_calculator.py:test_calculation
(mutiply)]

- Expected result and actual failure: The expeted result was ("OK", 63.0 "")
because it called function process_calculation("multiply", "9", "7"), Actual
result was NotImplementedError because the supplied stub was unfinished, and
the logic was missing

- Before/fix commits: Before: 2b8ad075364b72a3b975d1377c700aeb719f0ed4, After:
Fix: fd189a2c86cb0e3ae3fd9410ab2740cab325fb85

- Failing/passing local runs:
[python3 -m pytest -v > evidence/local-before.txt
2>&1]
[Failed: 1 failed, NotImplementedError]
[Saved Log: evidence/local-before.txt]
[python3 -m pytest -v > evidence/local-after.txt 2>&1]
[Passed: all tests passed]
[Saved log: evidence/local-after.txt]

- Failing/passing CI runs:

[Failing run: https://github.com/CyberFox101/calculator/actions/runs/45049387329]
[commit: 2529067 (short hash)]
[Saved file: evidence/ci-before.pdf]
[Passing run: https://github.com/CyberFox101/calculator/actions/runs/45049920548]
[commit: fd189a2 (short hash)]
[Saved file: evidence/ci-after.pdf]

- CI diagnosis:
The main CI workflow was ran by a push event via git push, and the runner was
ubuntu latest such as seen in the .yml file, the test job failed during pytest
and the log showed NotImplementedError raised via process_calculation()

- Cause and implementation fix: 
It was caused by a stub implementation which raised the error, to fix this
i implemented said logic to validate the inputs of numbers, and operators, and
validated this, and this then lead to it test passing localy as well as passing
in CI

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: 
['python3 batch_runner.py data/normal.csv results.csv
(all rows returned 'OK') and exit status 0
python3 batch_runner.py data/mixed.csv
evidence/mixed-results.csv > evidence/mixed-diagnostics.txt 2>&1 (exit status 0)
Saved output 'evidence/mixed-results.csv and diagnosistics
evidence/mixed-diagnostics.txt]

- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]

- Mixed-run interpretation: [summary, one error and later successful records]
Summary: evidence/mixed-results.csv shows 8 rows processed and one error is row
2 via division by zero and this occurred because the second number entered
during divison was zero causing an error or incompatable calculation. However,
a successful record was on row 3 still ran and completed and eventually returned
'OK'


- Python version and Docker environment: [python version: 3.12.3, Docker Version to be
added later: ]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.

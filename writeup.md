# Week 6 Habit Tracker

## Guardrails

Install the development dependencies with
`python -m pip install -r requirements-dev.txt`. Black checks formatting,
Ruff checks lint, and pytest checks application behavior.

```sh
python -m black --check main.py test_main.py
python -m ruff check main.py test_main.py
python -m pytest -q
```

The baseline suite passed three tests. Each feature branch passed all four
tests on that branch, along with Black and Ruff. A temporary failing test
caused pytest to exit with status 1.

## Feature branches

- [PR #1](https://github.com/aoufimad378-gif/week-06-habit-tracker/pull/1)
  validates habit names and check-in dates. The follow-up test verifies that
  the validation errors explain how to correct the input.
- [PR #2](https://github.com/aoufimad378-gif/week-06-habit-tracker/pull/2)
  adds the seven-day summary. The follow-up test freezes the date to verify
  the lower and upper boundaries consistently.

## Review status

The pull requests are open. The CodeRabbit reviews and the comparison of
student and reviewer findings are pending.

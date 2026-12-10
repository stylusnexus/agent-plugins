# Hardening eval cases

Each case builds a small project, asks a question, and grades the answer.
`*-flawed` and `hard-*` cases hold a planted flaw. `*-clean` cases check that
the audit does not invent one.

Run from `plugins/hardening`:

```bash
claude plugin eval . --scaffold --judge-model claude-sonnet-5-5 --no-publish --max-cost-usd 6
```

`--scaffold` runs each case's `fixture.sh` as you. Read a new one before you run it.
A full run costs real money. Use `--case <name>` for one case.

Rules for a new case:

- State one checkable pass condition per case.
- Never put the expected answer in a skill or in the fixture.
- When a case fails, check the case and the grader before you change the skill.

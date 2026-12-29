# Changelog

## 1.6.19

### Added

- The feature-map skill in Ship Pipeline writes `docs/feature-map/` in a project: how to start it safely, an index of every feature, tested steps for the main ones, and a warning when the index drifts. `prove-it` reads the map when there is one. See [#281](https://github.com/stylusnexus/agent-plugins/issues/281).

### Changed

- `efficient-frontier-routing` names the current models for each tier and gives a Codex example. See [#279](https://github.com/stylusnexus/agent-plugins/issues/279).

## 1.6.18

### Added

- Legal Prep adds nine skills for contract review, NDA triage, signature preparation and other everyday legal questions. They flag issues and never sign or send. See [#273](https://github.com/stylusnexus/agent-plugins/issues/273).
- Product Strategy adds specs, sprint scoping, metrics reviews and status updates. Design Suite adds user research and developer handoff. Go To Market adds performance reports and brand reviews. See [#273](https://github.com/stylusnexus/agent-plugins/issues/273).

## 1.6.17

### Added

- The build-ready skill in Ship Pipeline suggests and builds issues labeled `agent-ready`, and stops at open pull requests. See [#267](https://github.com/stylusnexus/agent-plugins/issues/267).

### Changed

- `review-merge-pipeline` writes `Ships #N` when a pull request merges into a branch that is not production, and `deploy` closes those issues after the release. See [#267](https://github.com/stylusnexus/agent-plugins/issues/267).

## 1.6.16

### Added

- The repo-status-report skill in Reporting Comms writes a weekly, monthly or quarterly status report for a repository, with what is live in production and what blocks what. See [#259](https://github.com/stylusnexus/agent-plugins/issues/259) and [#261](https://github.com/stylusnexus/agent-plugins/issues/261).

## 1.6.15

### Fixed

- The README, the npm description and the CLI help give the correct count of ten skill packs. See [#253](https://github.com/stylusnexus/agent-plugins/issues/253).

## 1.6.14

### Fixed

- The auth-hardening skill in Hardening no longer tells Next.js apps to rotate with numbered `AUTH_SECRET` variables, which drops every session. See [#247](https://github.com/stylusnexus/agent-plugins/issues/247).
- The webhook-reliability example treats only a collision on the event table as a duplicate. See [#247](https://github.com/stylusnexus/agent-plugins/issues/247).

## 1.6.13

### Added

- Not-proven rules in the prove-it and review-merge-pipeline skills of Ship Pipeline. See [#238](https://github.com/stylusnexus/agent-plugins/issues/238).

## 1.6.12

### Added

- trademark-prep skill in Legal Prep, with three read-only helper agents: trademark-searcher, trademark-conflict-analyst and specimen-checker. It prepares a mark for trademark counsel and is not legal advice. See [#240](https://github.com/stylusnexus/agent-plugins/issues/240).

### Changed

- Added trademark-prep to the Legal Prep workflow diagram and README.

## 1.6.11

### Added

- Screenshot Feedback in Design Suite. Review test screenshots with design agents, rank the findings, and apply only the changes you approve. See [#221](https://github.com/stylusnexus/agent-plugins/issues/221).

### Changed

- Documented the Screenshot Feedback workflow alongside Creative Partner in the Design Suite README and workflow diagram.

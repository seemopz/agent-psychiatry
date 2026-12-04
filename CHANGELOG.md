# Changelog

## [1.0.0](https://github.com/seemopz/agent-psychiatry/compare/v0.6.0...v1.0.0) (2026-12-04)


### ⚠ BREAKING CHANGES

* skill, plugin, data folder and environment variable names changed.

### Features

* rename the repo to agent-psychiatry and its skills ([#17](https://github.com/seemopz/agent-psychiatry/issues/17)) ([bc059c8](https://github.com/seemopz/agent-psychiatry/commit/bc059c8f0f3da8a51e3e392d80a2cf307447d6b8))

## [0.6.0](https://github.com/seemopz/agent-therapist/compare/v0.5.0...v0.6.0) (2026-12-04)


### Features

* **agent-therapist:** add a summary and table to the status block ([#15](https://github.com/seemopz/agent-therapist/issues/15)) ([52e668e](https://github.com/seemopz/agent-therapist/commit/52e668e244cac9ddff0f31fedf0275468e139e75))
* **design-system:** add skill that settles a product's design before coding ([#16](https://github.com/seemopz/agent-therapist/issues/16)) ([855ec3a](https://github.com/seemopz/agent-therapist/commit/855ec3a4a169fcbc372c44e9d6f54389610f263e))


### Bug Fixes

* **agent-therapist:** skip subagent mode rule when a plugin hook adds it ([#13](https://github.com/seemopz/agent-therapist/issues/13)) ([2df929a](https://github.com/seemopz/agent-therapist/commit/2df929a2f4aacc5f5c90610903c5d5e97b0e96d3))
* **preprompt:** improve Codex invocation and formatting ([579bb40](https://github.com/seemopz/agent-therapist/commit/579bb40e9a07ba28863682ec18b16a74944f9e6f))

## [0.5.0](https://github.com/seemopz/agent-therapist/compare/v0.4.0...v0.5.0) (2026-11-29)


### Features

* **agent-therapist:** flag instruction patterns that hurt Fable 5 ([#9](https://github.com/seemopz/agent-therapist/issues/9)) ([b91f307](https://github.com/seemopz/agent-therapist/commit/b91f3079a05910ac593c1f168820de129c35f9fd))
* status block after each task ([#12](https://github.com/seemopz/agent-therapist/issues/12)) ([25136f0](https://github.com/seemopz/agent-therapist/commit/25136f03258b0171c7df725ebe0f70a8131c23ef))


### Bug Fixes

* align skills with current Claude Code, Codex and prompting docs ([#11](https://github.com/seemopz/agent-therapist/issues/11)) ([7aa83bf](https://github.com/seemopz/agent-therapist/commit/7aa83bf10fa93a2795c93ebe6b3eec7c54fa3695))

## [0.4.0](https://github.com/seemopz/agent-therapist/compare/v0.3.0...v0.4.0) (2026-11-20)


### ⚠ BREAKING CHANGES

* **sleepless:** no `sleepless/<date>` branch and no `SLEEPLESS-REPORT.md` in the repo root anymore; the shift ends with one PR per task.

### Features

* **agent-therapist:** carry the session's mode into subagent briefs ([#8](https://github.com/seemopz/agent-therapist/issues/8)) ([258b153](https://github.com/seemopz/agent-therapist/commit/258b153da7d7a1755a1e940898d466dddd765e96))
* **agent-therapist:** start new sessions directly when handing off ([18b9214](https://github.com/seemopz/agent-therapist/commit/18b921406246a92306380867e27b1e265900da51))
* run sleepless tasks and session hand-offs as real sessions ([3f02402](https://github.com/seemopz/agent-therapist/commit/3f024023b422972fa2cfaf8f83b5c8708a6a4a43))
* **sleepless:** opt-in merge mode and lean, clean shifts ([#5](https://github.com/seemopz/agent-therapist/issues/5)) ([60ea85c](https://github.com/seemopz/agent-therapist/commit/60ea85c7659fed7eae7a4d859205b7a7cf751d8e))
* **sleepless:** run each task in its own session, branch and PR ([28f08e9](https://github.com/seemopz/agent-therapist/commit/28f08e93a72f275fdab2fd3a5940231c7b6c5f76))


### Bug Fixes

* **ci:** run the Linux tests on ubuntu-24.04, which still has Python 3.9 ([#7](https://github.com/seemopz/agent-therapist/issues/7)) ([2b1a91d](https://github.com/seemopz/agent-therapist/commit/2b1a91d45f1bc1134535c7e0136adaea0e28b5e0))
* **sleepless:** only the user or the deadline ends a stop, time or hours shift ([#6](https://github.com/seemopz/agent-therapist/issues/6)) ([e07779f](https://github.com/seemopz/agent-therapist/commit/e07779fdabac22a9ea96913f443a21e94c2f5d33))
* **tests:** pass a POSIX path in the worker delete guard test ([a012580](https://github.com/seemopz/agent-therapist/commit/a0125808b63790bb0d2e638e523b929ad467ea8a))

## [0.3.0](https://github.com/seemopz/agent-therapist/compare/v0.2.0...v0.3.0) (2026-11-06)


### Features

* add update mode that only runs what is new since the last run ([#3](https://github.com/seemopz/agent-therapist/issues/3)) ([2017d53](https://github.com/seemopz/agent-therapist/commit/2017d5330528648b0188fe79f69ee867f127ae3d))
* **agent-therapist:** recommend an option for every question ([#7](https://github.com/seemopz/agent-therapist/issues/7)) ([608577e](https://github.com/seemopz/agent-therapist/commit/608577e20bfd6651fc7c0bc891efda1fb0d8b4ac))
* **preprompt:** add skill that turns an idea into a finished Claude prompt ([#8](https://github.com/seemopz/agent-therapist/issues/8)) ([38da439](https://github.com/seemopz/agent-therapist/commit/38da4399f06abe484cf5fc5bffa81a0c53ddf4a2))
* **sleepless:** add autonomous work shift skill ([#5](https://github.com/seemopz/agent-therapist/issues/5)) ([99f57d8](https://github.com/seemopz/agent-therapist/commit/99f57d8c713a6d9eed364e64f8278d6474986600))


### Bug Fixes

* harden agent workflows and add Codex setup guidance ([#9](https://github.com/seemopz/agent-therapist/issues/9)) ([930bb7e](https://github.com/seemopz/agent-therapist/commit/930bb7e43af7e497579777814c36cdcd18a722bf))
* **tests:** preserve Windows environment for hook subprocesses ([bfd1407](https://github.com/seemopz/agent-therapist/commit/bfd1407c4116f9518d7229e472672ce87926d944))
* **tests:** preserve Windows environment for hook subprocesses ([5cb2417](https://github.com/seemopz/agent-therapist/commit/5cb24174acb530ab4a3eaba68cbebebb7a21c7b0))


### Documentation

* add MIT license ([#2](https://github.com/seemopz/agent-therapist/issues/2)) ([1111f84](https://github.com/seemopz/agent-therapist/commit/1111f846fc29f66e108a90bc2b269a4066f2c9c5))
* restructure README around both skills ([#6](https://github.com/seemopz/agent-therapist/issues/6)) ([dc8016f](https://github.com/seemopz/agent-therapist/commit/dc8016fb3f5fbcd2e820747a76948c76a61197a8))

## [0.2.0](https://github.com/Seemops1337/agent-therapist/compare/v0.1.0...v0.2.0) (2026-09-24)


### Features

* initial public history ([ca5a3f7](https://github.com/Seemops1337/agent-therapist/commit/ca5a3f761f58dcc3697d47cdc0083474c99c5189))

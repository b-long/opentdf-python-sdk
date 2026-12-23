# Changelog

## [0.13.3](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.13.2...otdf-python-v0.13.3) (2026-12-23)


### Bug Fixes

* remove references to legacy (gopy) version ([#244](https://github.com/b-long/opentdf-python-sdk/issues/244)) ([9cc4f15](https://github.com/b-long/opentdf-python-sdk/commit/9cc4f15072c04d9cd73ebcab5fe83fca89b1faa8))
* various nits & documentation bugs ([#247](https://github.com/b-long/opentdf-python-sdk/issues/247)) ([89c182c](https://github.com/b-long/opentdf-python-sdk/commit/89c182c0fc56956f34c92eb92c44b5b3238147f5))

## [0.13.2](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.13.1...otdf-python-v0.13.2) (2026-12-08)


### Bug Fixes

* **ci:** let Dependabot update uv.lock ([#225](https://github.com/b-long/opentdf-python-sdk/issues/225)) ([addc57e](https://github.com/b-long/opentdf-python-sdk/commit/addc57e2d17d8c4b8f5a5c65965d867f87685495))
* give each new policy a random UUID instead of the nil UUID ([#220](https://github.com/b-long/opentdf-python-sdk/issues/220)) ([bc8d02b](https://github.com/b-long/opentdf-python-sdk/commit/bc8d02b92622da01291e9d6b3f2cd2ac8f2d1eee))

## [0.13.1](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.13.0...otdf-python-v0.13.1) (2026-12-01)


### Bug Fixes

* integrate with otdfctl v0.41.0 ([#215](https://github.com/b-long/opentdf-python-sdk/issues/215)) ([932b789](https://github.com/b-long/opentdf-python-sdk/commit/932b78936fae278d9e37a57a926a183f18a3cc3c))

## [0.13.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.12.0...otdf-python-v0.13.0) (2026-11-10)


### Features

* sync platform & protos to OpenTDF v0.30.0 ([#206](https://github.com/b-long/opentdf-python-sdk/issues/206)) ([6d7ad63](https://github.com/b-long/opentdf-python-sdk/commit/6d7ad63e5ef73c71a897a74b62cfa1e7db0105a2))

## [0.12.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.11.0...otdf-python-v0.12.0) (2026-11-01)


### ⚠ BREAKING CHANGES

* **tdf:** TDF archives are now written with the spec-mandated manifest.json entry instead of 0.manifest.json. Readers accept both names. Older readers that only look for 0.manifest.json (e.g. earlier otdfctl releases) cannot open these files; see the README interoperability note.

### Features

* **tdf:** spec-compliant container — manifest.json entry, payload from payload.url ([#188](https://github.com/b-long/opentdf-python-sdk/issues/188)) ([4216468](https://github.com/b-long/opentdf-python-sdk/commit/42164681ddae1cc161331f835b3358dc7442052f))


### Bug Fixes

* add zizmor & harden GitHub Actions workflows ([#197](https://github.com/b-long/opentdf-python-sdk/issues/197)) ([e7a7014](https://github.com/b-long/opentdf-python-sdk/commit/e7a7014627f955d4d135333fa685920397bb9a5d))
* bump minor for breaking changes before 1.0 ([#202](https://github.com/b-long/opentdf-python-sdk/issues/202)) ([d73ff61](https://github.com/b-long/opentdf-python-sdk/commit/d73ff619097790196bf2fa2cbd4c108bcbb2df71))
* cleanup code & disable nanotdf tests ([#187](https://github.com/b-long/opentdf-python-sdk/issues/187)) ([4f4df90](https://github.com/b-long/opentdf-python-sdk/commit/4f4df903eec6842ceeda1cb3927be62ceffa80b1))
* preserve empty platform discovery configuration ([#185](https://github.com/b-long/opentdf-python-sdk/issues/185)) ([0d16a71](https://github.com/b-long/opentdf-python-sdk/commit/0d16a714e812c7127ddbc98820ceb3ad4d6f18ef))
* remove duplicated parsing in `sdk.py` ([#192](https://github.com/b-long/opentdf-python-sdk/issues/192)) ([6c4785f](https://github.com/b-long/opentdf-python-sdk/commit/6c4785f96a307be979254561eed421dfee2f225f))
* upgrade OpenTDF platform from v0.8.1 to v0.29.0 ([#201](https://github.com/b-long/opentdf-python-sdk/issues/201)) ([7f27159](https://github.com/b-long/opentdf-python-sdk/commit/7f27159506e27b4262a119a26e79e2e3b6dc7e2e))

## [0.11.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.10.2...otdf-python-v0.11.0) (2026-09-15)


### Features

* run platform int. tests via `docker compose` ([#177](https://github.com/b-long/opentdf-python-sdk/issues/177)) ([2dd828e](https://github.com/b-long/opentdf-python-sdk/commit/2dd828ec90ea82c6e435b2d5c874cefb9eb172cc))

## [0.10.2](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.10.1...otdf-python-v0.10.2) (2026-08-20)

### Security

* bump cryptography to 50.0.0, addressing [CVE-2026-69247](https://github.com/advisories/GHSA-g6cj-pr64-35w5).  Recommend all users update to the latest version.

### Miscellaneous Chores

* release ([c7f1b04](https://github.com/b-long/opentdf-python-sdk/commit/c7f1b0483f550a5888c2943c203a815d6ca4d0d2))

## [0.10.1](.../compare/otdf-python-v0.10.0...otdf-python-v0.10.1) (2026-07-26)

### Security

* bump setuptools to 83.0.0, fixing a MANIFEST.in exclusion bypass
  ([CVE-2026-59890](https://github.com/advisories/GHSA-h35f-9h28-mq5c))

### Bug Fixes

* remove mention of nonexistent develop branch (#175) (c3d6ab9)

## [0.10.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.9.1...otdf-python-v0.10.0) (2026-07-14)


### Features

* **cli:** add supports subcommand and xtest env auth fallbacks ([#167](https://github.com/b-long/opentdf-python-sdk/issues/167)) ([39a5c8f](https://github.com/b-long/opentdf-python-sdk/commit/39a5c8f1b25f400b8a6d82b529944903330612dd))


### Bug Fixes

* **main:** normalize URL key in `_validate_kas_infos` ([#170](https://github.com/b-long/opentdf-python-sdk/issues/170)) ([aab88f7](https://github.com/b-long/opentdf-python-sdk/commit/aab88f702f8eb9adf1fa22fc2e3ea7ee62d28a6b))

## [0.9.1](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.9.0...otdf-python-v0.9.1) (2026-06-30)


### Bug Fixes

* publish wheels & sdists to PyPI ([#165](https://github.com/b-long/opentdf-python-sdk/issues/165)) ([eb967c3](https://github.com/b-long/opentdf-python-sdk/commit/eb967c308917b33e269f3f72ec6574f01a305743))

## [0.9.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.8.0...otdf-python-v0.9.0) (2026-06-30)


### Features

* **main:** update to service/v0.16.0 ([#154](https://github.com/b-long/opentdf-python-sdk/issues/154)) ([700dfb4](https://github.com/b-long/opentdf-python-sdk/commit/700dfb4d0d180a874f50adb682111cd43fd98692))


### Bug Fixes

* add 'twine check' step to CI workflows ([#163](https://github.com/b-long/opentdf-python-sdk/issues/163)) ([a1d4a5f](https://github.com/b-long/opentdf-python-sdk/commit/a1d4a5f59990e19d418e516c52db058f4dc0b7a9))
* enable dependabot ([#157](https://github.com/b-long/opentdf-python-sdk/issues/157)) ([f6f6f95](https://github.com/b-long/opentdf-python-sdk/commit/f6f6f953d27b2ec9b0bd40b65dfca01b44846ee6))

## [0.8.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.7.3...otdf-python-v0.8.0) (2026-06-10)


### Features

* **main:** update proto GIT_TAG to service/v0.14.0 ([#141](https://github.com/b-long/opentdf-python-sdk/issues/141)) ([7d5a5b6](https://github.com/b-long/opentdf-python-sdk/commit/7d5a5b608a37b763ac84fb017b1bcc44604ee851))

## [0.7.3](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.7.2...otdf-python-v0.7.3) (2026-06-05)


### Bug Fixes

* build wheel directly from source to resolve proto force-include path ([e08b72b](https://github.com/b-long/opentdf-python-sdk/commit/e08b72b4b1610c0ac20f939578a10af737122ade))

## [0.7.2](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.7.1...otdf-python-v0.7.2) (2026-06-05)


### Bug Fixes

* fix D205 docstring formatting across otdf-python source files ([#149](https://github.com/b-long/opentdf-python-sdk/issues/149)) ([951fa33](https://github.com/b-long/opentdf-python-sdk/commit/951fa33d541f4662c1b6ec8d5cccd08ab8e03b50))
* fix/increase testing, fix misconfiguration ([#148](https://github.com/b-long/opentdf-python-sdk/issues/148)) ([1dc8c45](https://github.com/b-long/opentdf-python-sdk/commit/1dc8c4557bdcbcbf74b2f663c4e190664047cb7f))
* **main:** fix release issue, required arguments from workspace root ([#147](https://github.com/b-long/opentdf-python-sdk/issues/147)) ([668f00a](https://github.com/b-long/opentdf-python-sdk/commit/668f00a083990b5cea686e5885216e0359ceaf55))
* use --package flag with uv version for workspace layout ([#144](https://github.com/b-long/opentdf-python-sdk/issues/144)) ([12acfbb](https://github.com/b-long/opentdf-python-sdk/commit/12acfbb4f8d99c8c745f35cbd7bddfc41e63b8b4))

## [0.7.1](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.7.0...otdf-python-v0.7.1) (2026-06-04)


### Documentation

* fix project structure path in README ([#145](https://github.com/b-long/opentdf-python-sdk/issues/145)) ([c10f98b](https://github.com/b-long/opentdf-python-sdk/commit/c10f98bb67e823a8bd061c8100d8493d2083699f))

## [0.7.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.6.0...otdf-python-v0.7.0) (2026-06-04)


### Features

* **main:** upgrade from `httpx` to `httpx2`, update other dependencies & switch to uv workspace layout ([#142](https://github.com/b-long/opentdf-python-sdk/issues/142)) ([649f63c](https://github.com/b-long/opentdf-python-sdk/commit/649f63ce4eee4b564b92afd3dbda2b3e3d55803e))

## [0.6.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.5.0...otdf-python-v0.6.0) (2026-05-21)


### Features

* **main:** update to service v 0.12.0 ([#139](https://github.com/b-long/opentdf-python-sdk/issues/139)) ([125b12b](https://github.com/b-long/opentdf-python-sdk/commit/125b12b24aa89fceeca56e5878728ac329dd8659))

## [0.5.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.4.4...otdf-python-v0.5.0) (2026-05-08)


### Features

* **main:** update proto GIT_TAG to service/v0.8.0 ([#137](https://github.com/b-long/opentdf-python-sdk/issues/137)) ([05ea9a4](https://github.com/b-long/opentdf-python-sdk/commit/05ea9a4c2dcf23d2a709e421802f45ddb89d2ace))

## [0.4.4](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.4.3...otdf-python-v0.4.4) (2026-04-30)


### Bug Fixes

* **proto-gen:** fix buf plugin path replacement, GIT_TAG, and generated_dir ([#135](https://github.com/b-long/opentdf-python-sdk/issues/135)) ([88d227d](https://github.com/b-long/opentdf-python-sdk/commit/88d227d83eb5e1903e5a2ef86dc38ea016885f60))

## [0.4.3](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.4.2...otdf-python-v0.4.3) (2026-02-05)


### Bug Fixes

* implement KAS allowlist functionality ([#129](https://github.com/b-long/opentdf-python-sdk/issues/129)) ([c1306da](https://github.com/b-long/opentdf-python-sdk/commit/c1306da24eb27f80bb3f1c11cea0f24175b5fd23))

## [0.4.2](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.4.1...otdf-python-v0.4.2) (2026-01-07)


### ⚠ BREAKING CHANGES

* **main:** Upgrade from connect-python 0.4.2 to 0.6.0

### Bug Fixes

* **main:** ensure compatibility with the latest `connect-python` ([#123](https://github.com/b-long/opentdf-python-sdk/issues/123)) ([4d160db](https://github.com/b-long/opentdf-python-sdk/commit/4d160dbed2bdedc4baaa807f97903aad710de943))


### Miscellaneous Chores

* release 0.4.2 ([a840f28](https://github.com/b-long/opentdf-python-sdk/commit/a840f284bed82a4b7de170ca1224bd232108047b))

## [0.4.1](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.4.0...otdf-python-v0.4.1) (2025-12-09)


### Bug Fixes

* preserve exception chain ([#119](https://github.com/b-long/opentdf-python-sdk/issues/119)) ([09984b8](https://github.com/b-long/opentdf-python-sdk/commit/09984b843b369a6d2c76dc8a81d6315f195ea773))

## [0.4.0](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.3.5...otdf-python-v0.4.0) (2025-11-20)


### Features

* add Python 3.14 support & fix pre-commit ([#117](https://github.com/b-long/opentdf-python-sdk/issues/117)) ([b89edfc](https://github.com/b-long/opentdf-python-sdk/commit/b89edfc70b13139691b7d2a11b256f59b457176d))

## [0.3.5](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.3.4...otdf-python-v0.3.5) (2025-11-10)


### Bug Fixes

* NanoTDF support ([#114](https://github.com/b-long/opentdf-python-sdk/issues/114)) ([8f09297](https://github.com/b-long/opentdf-python-sdk/commit/8f092976f6473db7738a86d7ec30dc9ebbcb6a3a))

## [0.3.4](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.3.3...otdf-python-v0.3.4) (2025-10-04)

### Chores

* chore: remove placeholders  ([#110](https://github.com/b-long/opentdf-python-sdk/issues/110))


### Bug Fixes

* update ruff ([#108](https://github.com/b-long/opentdf-python-sdk/issues/108)) ([5e4c796](https://github.com/b-long/opentdf-python-sdk/commit/5e4c796a8c1fc10b206cd2769f7c8548903ad3c1))

## [0.3.3](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.3.2...otdf-python-v0.3.3) (2025-09-17)


### Bug Fixes

* improve docs ([#106](https://github.com/b-long/opentdf-python-sdk/issues/106)) ([49aa4ae](https://github.com/b-long/opentdf-python-sdk/commit/49aa4aea5e576c20b3e26c852331de8b0469742f))

## [0.3.2](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.3.1...otdf-python-v0.3.2) (2025-09-12)


### Bug Fixes

* fix release-please configuration ([#104](https://github.com/b-long/opentdf-python-sdk/issues/104)) ([3b1c949](https://github.com/b-long/opentdf-python-sdk/commit/3b1c949680b1c4e8ec5bae5d2dbb2f18dc53b559))

## [0.3.1](https://github.com/b-long/opentdf-python-sdk/compare/otdf-python-v0.3.0...otdf-python-v0.3.1) (2025-09-12)


### Bug Fixes

* testing improvements ([#102](https://github.com/b-long/opentdf-python-sdk/issues/102)) ([8e82361](https://github.com/b-long/opentdf-python-sdk/commit/8e8236190df157da8ab7fda0b6dfb9cd78bae3bf))

## [0.3.0](https://github.com/b-long/opentdf-python-sdk/compare/v0.2.20...otdf-python-v0.3.0) (2025-09-11)


### ⚠ BREAKING CHANGES

* rewrite in pure Python ([#62](https://github.com/b-long/opentdf-python-sdk/issues/62))

### Features

* configure release-please ([#74](https://github.com/b-long/opentdf-python-sdk/issues/74)) ([439becd](https://github.com/b-long/opentdf-python-sdk/commit/439becd82a5faf834a190516b64e21aa331c0176))

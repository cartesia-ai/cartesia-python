# Changelog

## [5.9.0](https://github.com/cartesia-ai/cartesia-python/compare/v5.8.0...v5.9.0) (2026-12-29)


### Features

* **agents:** add config_overrides to batch call recipients ([44af87c](https://github.com/cartesia-ai/cartesia-python/commit/44af87c5ba554ddd320af227ff248ac667ae1f4e))
* **agents:** send a test event to a webhook ([59e8349](https://github.com/cartesia-ai/cartesia-python/commit/59e8349ce0447b5c743694056c4cb319c8e0dd68))
* **voices:** add najdi-arabic and ecuadorian accents ([263383d](https://github.com/cartesia-ai/cartesia-python/commit/263383d238d01f85a69b4a5fc34793331ef1d249))


### Documentation

* **examples:** small fixes to TTS, STT and infill examples ([#41](https://github.com/cartesia-ai/cartesia-python/issues/41)) ([d55db9c](https://github.com/cartesia-ai/cartesia-python/commit/d55db9c32163a3192deea4481714d66ce3539d37))


### Build System

* **deps:** bump astral-sh/setup-uv from 10.4.1 to 10.4.2 ([#42](https://github.com/cartesia-ai/cartesia-python/issues/42)) ([80efbb5](https://github.com/cartesia-ai/cartesia-python/commit/80efbb598483cb1fa2a4bbdba1a1220477be42be))

## [5.8.0](https://github.com/cartesia-ai/cartesia-python/compare/v5.7.0...v5.8.0) (2026-12-19)


### Features

* **agents:** add config_overrides to outbound calls ([d4936d7](https://github.com/cartesia-ai/cartesia-python/commit/d4936d7c4b0f20dd5cf1f66776b17a5017026fca))


### Documentation

* **examples:** raise on WebSocket error events instead of printing ([#40](https://github.com/cartesia-ai/cartesia-python/issues/40)) ([6bd6a7b](https://github.com/cartesia-ai/cartesia-python/commit/6bd6a7b892ec5ba6a20d86e6248c232c646490d4))

## [5.7.0](https://github.com/cartesia-ai/cartesia-python/compare/v5.6.1...v5.7.0) (2026-12-17)


### Features

* **agents:** add initial_message to language presets ([8e3a318](https://github.com/cartesia-ai/cartesia-python/commit/8e3a31800319dabdd27427abae05f717203d1c94))


### Bug Fixes

* use live accent ids in AttachVoiceAccent ([1bb6526](https://github.com/cartesia-ai/cartesia-python/commit/1bb65265f88a8d91c6002b262c80a6bfe29b7e61))


### Documentation

* **examples:** use 80 ms chunks for streaming STT ([#147](https://github.com/cartesia-ai/cartesia-python/issues/147)) ([0cfba42](https://github.com/cartesia-ai/cartesia-python/commit/0cfba4280ab7ae4f63ffc621d04ca2bc9bf3dfe8))
* flush_id starts at 0, not 1 ([#36](https://github.com/cartesia-ai/cartesia-python/issues/36)) ([4b1723a](https://github.com/cartesia-ai/cartesia-python/commit/4b1723aca1ea2f6d58e99e7a40a5078315c43b36))
* **stt:** suggest 80 ms audio chunks in websocket descriptions ([8f43c45](https://github.com/cartesia-ai/cartesia-python/commit/8f43c450a43fb3afc4fb81dd048259bbaaa57dc3))

## [5.6.1](https://github.com/cartesia-ai/cartesia-python/compare/v5.6.0...v5.6.1) (2026-12-17)


### Bug Fixes

* **stt:** correct turn detection defaults and end timeout description ([c355823](https://github.com/cartesia-ai/cartesia-python/commit/c355823c42879795593681ec92ca3b728058fe31))


### Chores

* update uv.lock to 5.6.0 ([#43](https://github.com/cartesia-ai/cartesia-python/issues/43)) ([25ac155](https://github.com/cartesia-ai/cartesia-python/commit/25ac1554afd9be2b1a8dd2a0d254632d7d7f7c8b))

## [5.6.0](https://github.com/cartesia-ai/cartesia-python/compare/v5.5.0...v5.6.0) (2026-12-16)


### Features

* **agents:** add say_verbatim system tool ([bd87090](https://github.com/cartesia-ai/cartesia-python/commit/bd870908737ff3bd25f63163d46bba0ee390f8d3))


### Chores

* merge production main into staging ([5d76bc5](https://github.com/cartesia-ai/cartesia-python/commit/5d76bc5ede74cbb15169be2f4a953a7f8f6ab7f5))


### Documentation

* **phone-numbers:** accept a SIP user as a SIP trunk number ([db345fb](https://github.com/cartesia-ai/cartesia-python/commit/db345fbc904cd701c0bd00caa0a8afe6fed192d5))

## [5.5.0](https://github.com/cartesia-ai/cartesia-python/compare/v5.4.0...v5.5.0) (2026-12-10)


### Features

* **agents:** add initiation_webhook_id to managed agent config ([#136](https://github.com/cartesia-ai/cartesia-python/issues/136)) ([15b70b8](https://github.com/cartesia-ai/cartesia-python/commit/15b70b8042e98ad5e31c4e3b669d86c8afe09edf))

## [5.4.0](https://github.com/cartesia-ai/cartesia-python/compare/v5.3.1...v5.4.0) (2026-12-09)


### Features

* add balance, concurrency, webhook, traffic allocation, and whoami operations ([#134](https://github.com/cartesia-ai/cartesia-python/issues/134)) ([26c13f2](https://github.com/cartesia-ai/cartesia-python/commit/26c13f2b77001fb3130673adabbc168caf7a55d5))

## [5.3.1](https://github.com/cartesia-ai/cartesia-python/compare/v5.3.0...v5.3.1) (2026-12-09)


### Build System

* **deps:** bump astral-sh/setup-uv from 10.3.3 to 10.4.0 ([#127](https://github.com/cartesia-ai/cartesia-python/issues/127)) ([d5ef8c9](https://github.com/cartesia-ai/cartesia-python/commit/d5ef8c9e3cafc3b01813517de3a5901f4b5aa5f1))

## [5.3.0](https://github.com/cartesia-ai/cartesia-python/compare/v5.2.0...v5.3.0) (2026-12-03)


### Features

* **voices:** accept accent ids added after the SDK was generated ([03f15db](https://github.com/cartesia-ai/cartesia-python/commit/03f15db0ebc17528ada4d60a0ec9db142022f5ad))

## [5.2.0](https://github.com/cartesia-ai/cartesia-python/compare/v5.1.0...v5.2.0) (2026-11-18)


### Features

* accept unlisted values for model, language, and emotion enums ([63895e1](https://github.com/cartesia-ai/cartesia-python/commit/63895e1f1aa10438d5661b3e194bdbc1b0bc489d))
* add agent sessions and usage, and fix SDK generation gaps ([1cdce87](https://github.com/cartesia-ai/cartesia-python/commit/1cdce87773c33554576578157e99802f36fb61ea))


### Build System

* **deps:** bump astral-sh/setup-uv from 10.3.0 to 10.3.3 ([#29](https://github.com/cartesia-ai/cartesia-python/issues/29)) ([8cdbba8](https://github.com/cartesia-ai/cartesia-python/commit/8cdbba815cd33a45518b68a4a075cd092e744229))

## [5.1.0](https://github.com/cartesia-ai/cartesia-python/compare/v5.0.0...v5.1.0) (2026-11-17)


### Features

* add agent sessions and usage, and fix SDK generation gaps ([ff63f12](https://github.com/cartesia-ai/cartesia-python/commit/ff63f12d2af2e96a5cd1c335e98044786149bcf5))

## [5.0.0](https://github.com/cartesia-ai/cartesia-python/compare/v4.2.0...v5.0.0) (2026-11-16)


### ⚠ BREAKING CHANGES

* map client.agents to managed agents for SDK 5.0

### Features

* map client.agents to managed agents for SDK 5.0 ([b2bfb7a](https://github.com/cartesia-ai/cartesia-python/commit/b2bfb7ace046f616eeb7127b9222c0e0a22888eb))
* **models:** expose supported synthesis languages ([ad27b84](https://github.com/cartesia-ai/cartesia-python/commit/ad27b84a0058d4ed28df58753e65f8b53073612c))
* sync OpenAPI operations with docs and add AgentSummary.is_managed ([de041d7](https://github.com/cartesia-ai/cartesia-python/commit/de041d73da73d7d4cc74f48f6bac5407fd815858))


### Bug Fixes

* sort types package imports ([#30](https://github.com/cartesia-ai/cartesia-python/issues/30)) ([5970f5f](https://github.com/cartesia-ai/cartesia-python/commit/5970f5fae682ac54ce0e33343e5e5bb68d338ab9))


### Chores

* avoid duplicate trunk sync statuses ([#27](https://github.com/cartesia-ai/cartesia-python/issues/27)) ([774afef](https://github.com/cartesia-ai/cartesia-python/commit/774afefbeeccb27ea16db1d17c1110737b8f0471))


### Documentation

* space separate auto-finalize transcript turns ([#26](https://github.com/cartesia-ai/cartesia-python/issues/26)) ([2968b94](https://github.com/cartesia-ai/cartesia-python/commit/2968b948b5358c7458b39fbd71509f176f51e669))


### Build System

* **deps:** bump astral-sh/setup-uv from 8.3.2 to 10.3.0 ([#25](https://github.com/cartesia-ai/cartesia-python/issues/25)) ([3cb0419](https://github.com/cartesia-ai/cartesia-python/commit/3cb04193202178ea2e4160e3a3ad86df82ab4982))

## [3.5.1](https://github.com/cartesia-ai/cartesia-python/compare/v3.5.0...v3.5.1) (2026-07-29)


### Bug Fixes

* **ci:** seal tracking files even when a staging push is missed ([166335c](https://github.com/cartesia-ai/cartesia-python/commit/166335c95df33fb94fb17a8a85beb67d2dd47eb5))

## [3.5.0](https://github.com/cartesia-ai/cartesia-python/compare/v3.4.0...v3.5.0) (2026-07-23)


### Features

* export LocalizeTargetLanguage, Gender, LocalizeDialect, and Emotion ([8d7c021](https://github.com/cartesia-ai/cartesia-python/commit/8d7c0214aceccb1143a1b2b6d2aa07be918ed28e))

## 3.4.0 (2026-07-21)

Full Changelog: [v3.3.0...v3.4.0](https://github.com/cartesia-ai/cartesia-python/compare/v3.3.0...v3.4.0)

### Features

* **stt:** add turn configs and key term prompting ([4bdcfa0](https://github.com/cartesia-ai/cartesia-python/commit/4bdcfa0268a918655db78231f46f52a069ff6b0e))
* **stt:** register STTAutoFinalizeCloseCommand as a named model ([13cf03a](https://github.com/cartesia-ai/cartesia-python/commit/13cf03ac75dad84ea93a47f53f083a14da19d4ac))
* **tts:** add sonic-latest model ([09fa0a7](https://github.com/cartesia-ai/cartesia-python/commit/09fa0a73511fb58baec28fb94b8ac8f8ae018b9a))
* **voices:** add ar, he, ta, te, and th localization languages ([09fa0a7](https://github.com/cartesia-ai/cartesia-python/commit/09fa0a73511fb58baec28fb94b8ac8f8ae018b9a))

### Bug Fixes

* catch asyncio.TimeoutError in async WebSocket receive() ([#91](https://github.com/cartesia-ai/cartesia-python/issues/91)) ([d2f5564](https://github.com/cartesia-ai/cartesia-python/commit/d2f55644a6bf6e6c1930c0dfd12cb5c914e11a9a))
* correct required properties for tts and stt ws errors ([988e6aa](https://github.com/cartesia-ai/cartesia-python/commit/988e6aafc4fb2c34b9129c1378e1c06019951be4))
* stt transcribe examples crash when more than 2 arguments are supplied ([#92](https://github.com/cartesia-ai/cartesia-python/issues/92)) ([b43e8a0](https://github.com/cartesia-ai/cartesia-python/commit/b43e8a04ff93888c90a7f1404b803baf6ada2d00))

### Refactors

* **stt:** inline auto-finalize command models into request union ([2021517](https://github.com/cartesia-ai/cartesia-python/commit/2021517f74a346c5f33727e676f4c5cd89061d7e))

## [3.4.0-b1](https://github.com/cartesia-ai/cartesia-python/compare/v3.3.0...v3.4.0-b1) (2026-07-17)


### Features

* **stt:** register STTAutoFinalizeCloseCommand as a named model ([13cf03a](https://github.com/cartesia-ai/cartesia-python/commit/13cf03ac75dad84ea93a47f53f083a14da19d4ac))


### Bug Fixes

* catch asyncio.TimeoutError in async WebSocket receive() ([#91](https://github.com/cartesia-ai/cartesia-python/issues/91)) ([d2f5564](https://github.com/cartesia-ai/cartesia-python/commit/d2f55644a6bf6e6c1930c0dfd12cb5c914e11a9a))
* correct required properties for tts and stt ws errors ([988e6aa](https://github.com/cartesia-ai/cartesia-python/commit/988e6aafc4fb2c34b9129c1378e1c06019951be4))
* stt transcribe examples crash when more than 2 arguments are supplied ([#92](https://github.com/cartesia-ai/cartesia-python/issues/92)) ([b43e8a0](https://github.com/cartesia-ai/cartesia-python/commit/b43e8a04ff93888c90a7f1404b803baf6ada2d00))


### Refactors

* **stt:** inline auto-finalize command models into request union ([2021517](https://github.com/cartesia-ai/cartesia-python/commit/2021517f74a346c5f33727e676f4c5cd89061d7e))

## 3.3.0 (2026-06-29)

Full Changelog: [v3.2.0...v3.3.0](https://github.com/cartesia-ai/cartesia-python/compare/v3.2.0...v3.3.0)

### Features

* add X-Cartesia-Client on REST and WebSocket requests ([#89](https://github.com/cartesia-ai/cartesia-python/issues/89)) ([ee738ac](https://github.com/cartesia-ai/cartesia-python/commit/ee738ac77ab2e4a9bc10396a4c4dee6152669c3a))

## 3.2.0 (2026-05-28)

Full Changelog: [v3.2.0-b1...v3.2.0](https://github.com/cartesia-ai/cartesia-python/compare/v3.2.0-b1...v3.2.0)

### Bug Fixes

* **stt:** correct transcribe params ([5a0be8e](https://github.com/cartesia-ai/cartesia-python/commit/5a0be8ea4c1a6842d61d8bfed4efc9248e3f1d4d))


### Documentation

* **stt:** improve examples ([5764f51](https://github.com/cartesia-ai/cartesia-python/commit/5764f5135b4a6a6a0b8b7cb0ee1cce22ae8c60f9))


### Refactors

* **stt:** fix errors from refactor ([69b0f2c](https://github.com/cartesia-ai/cartesia-python/commit/69b0f2cbe3858710bf3e82cb4b48da0170c35197))
* **stt:** rename external vad to manual finalize ([b757bc5](https://github.com/cartesia-ai/cartesia-python/commit/b757bc585a4d1c04303ac9bbcddbc8faaee2a7b5))

## 3.2.0-b1 (2026-05-25)

Full Changelog: [v3.1.0...v3.2.0-b1](https://github.com/cartesia-ai/cartesia-python/compare/v3.1.0...v3.2.0-b1)

### Features

* **api:** add realtime stt and model enums ([0c4d859](https://github.com/cartesia-ai/cartesia-python/commit/0c4d85924d8c5e0836acd99619bc429a3b41bcbb))
* **tts:** export each output format type ([e460d15](https://github.com/cartesia-ai/cartesia-python/commit/e460d1589092481b003e46d4765ab5819caeccd9))


### Bug Fixes

* **api:** make backward compatible and fix generated code ([c3ce3c7](https://github.com/cartesia-ai/cartesia-python/commit/c3ce3c753793d030c2ff4fc43ffbd883d90ba18c))
* **stt:** remove query params that were omitted ([6218d64](https://github.com/cartesia-ai/cartesia-python/commit/6218d64b6ea78ba88e67c402e3aac0744f3524ab))
* **tts:** make output format types backward compatible ([23d43f5](https://github.com/cartesia-ai/cartesia-python/commit/23d43f53cc5d5ea2904f745c1006a05cc65e39c7))


### Documentation

* **api:** improve formatting and grammar ([24036f2](https://github.com/cartesia-ai/cartesia-python/commit/24036f263004cc4ba103eeffee6ff237211d869c))
* **readme:** change examples to use sonic-latest ([892316e](https://github.com/cartesia-ai/cartesia-python/commit/892316e8f8b1eda357e7093e6002fd9dc27cc8b6))
* **stt:** add stt websocket examples ([cad9819](https://github.com/cartesia-ai/cartesia-python/commit/cad9819d6fb70b90777e18d3f45f2cce4adfe465))
* **stt:** change examples to respect pcm_s32le wav input ([dfe4c42](https://github.com/cartesia-ai/cartesia-python/commit/dfe4c4283c578a0b3bd9a3633bc8e9106f81bdc7))

## 3.1.0 (2026-05-22)

Full Changelog: [v3.1.0-b6...v3.1.0](https://github.com/cartesia-ai/cartesia-python/compare/v3.1.0-b6...v3.1.0)

### Bug Fixes

* **tts:** prevent orphaned ws connections from multiple enter calls ([d9c2b91](https://github.com/cartesia-ai/cartesia-python/commit/d9c2b910cb67c2c5c0398dd65ae6c68a1fd2e75b))


### Documentation

* **api:** fix doc links ([cf73e5d](https://github.com/cartesia-ai/cartesia-python/commit/cf73e5dea1217ed835012660aa48aabc04f26885))

## 3.1.0-b6 (2026-05-18)

Full Changelog: [v3.1.0-b5...v3.1.0-b6](https://github.com/cartesia-ai/cartesia-python/compare/v3.1.0-b5...v3.1.0-b6)

### Features

* **api:** add next_page to all paginated endpoints ([0744129](https://github.com/cartesia-ai/cartesia-python/commit/074412901a3287640d587b353b137e586eff704c))


### Bug Fixes

* **api:** undo next_page deprecation ([8226acb](https://github.com/cartesia-ai/cartesia-python/commit/8226acb8c607ff888e89a8f6d4a89e1ee1010f08))


### Documentation

* **metrics:** remove comment about next page function ([381c86b](https://github.com/cartesia-ai/cartesia-python/commit/381c86bfebb83e6f872fade5c2b153a9778a9dc3))

## 3.1.0-b5 (2026-05-18)

Full Changelog: [v3.1.0-b4...v3.1.0-b5](https://github.com/cartesia-ai/cartesia-python/compare/v3.1.0-b4...v3.1.0-b5)

### Features

* **api:** deprecate next_page ([5848128](https://github.com/cartesia-ai/cartesia-python/commit/5848128e12b67e0b352c34411841895b5e7ff4ff))
* **voices:** add voice country ([095cf14](https://github.com/cartesia-ai/cartesia-python/commit/095cf14c3c7599d708c59609d4394a7fad8bf041))


### Bug Fixes

* **tts:** wav output format type ([24f587e](https://github.com/cartesia-ai/cartesia-python/commit/24f587ef4043473373b566684f523d68cd7dc981))

## 3.1.0-b4 (2026-05-15)

Full Changelog: [v3.1.0-b3...v3.1.0-b4](https://github.com/cartesia-ai/cartesia-python/compare/v3.1.0-b3...v3.1.0-b4)

### Features

* **internal/types:** support eagerly validating pydantic iterators ([8d18837](https://github.com/cartesia-ai/cartesia-python/commit/8d18837a7de023019db29100ca959ccaaaa2beeb))


### Bug Fixes

* address newly introduced bugs ([92424e5](https://github.com/cartesia-ai/cartesia-python/commit/92424e5fae8d0a0ee5e427de661bc29ef800a356))
* **client:** add missing f-string prefix in file type error message ([2e1527f](https://github.com/cartesia-ai/cartesia-python/commit/2e1527fc0b4ce281a8373a17a16fbe338add0f13))
* fix examples ([351a34b](https://github.com/cartesia-ai/cartesia-python/commit/351a34b6c462203c80a0da529a0c6d6fbc53eaab))
* **tts:** add container to RawOutputFormat type ([1c6a8b3](https://github.com/cartesia-ai/cartesia-python/commit/1c6a8b30ea2cbc2632c52ca9b66c3acc7b054a6b))
* **tts:** change generation request to use the common raw output format param ([0d589e2](https://github.com/cartesia-ai/cartesia-python/commit/0d589e2e9245ef20db3b3bc6e31d87d99207f614))
* **tts:** make tts ws backward compatible ([d144869](https://github.com/cartesia-ai/cartesia-python/commit/d144869a47865b38090c5deda07abf21faea8ea8))
* **tts:** remove generate_ws method ([c716bae](https://github.com/cartesia-ai/cartesia-python/commit/c716baede568dd44da8a31f9e954689937627440))
* **tts:** rollback to cartesia version 2025-11-04 to support voice embedding ([245c8c1](https://github.com/cartesia-ai/cartesia-python/commit/245c8c1043f44574b2602095940d8be8aa1ef135))
* **voices:** correct required properties ([28ad6b4](https://github.com/cartesia-ai/cartesia-python/commit/28ad6b460c5f44ddaede2afc058705d1d04ba633))


### Documentation

* add example command to examples ([b610ce1](https://github.com/cartesia-ai/cartesia-python/commit/b610ce137e48eab2a1976c4710b65720804232d2))
* **tts:** change infill example back to use sonic-3 ([1c60aca](https://github.com/cartesia-ai/cartesia-python/commit/1c60acaf90cc6e812c9169903f5cec90a618b7bb))

## 3.1.0-b3 (2026-05-02)

Full Changelog: [v3.1.0-b2...v3.1.0-b3](https://github.com/cartesia-ai/cartesia-python/compare/v3.1.0-b2...v3.1.0-b3)

### Refactors

* **tts:** export protocols rather than internal classes ([0524fcb](https://github.com/cartesia-ai/cartesia-python/commit/0524fcba2c20e570da251ce609e68925c4b90b31))
* **tts:** move backcompat export ([3715ef3](https://github.com/cartesia-ai/cartesia-python/commit/3715ef3785d3937609bd07359434d1407a36350e))

## 3.1.0-b2 (2026-05-01)

Full Changelog: [v3.1.0-b1...v3.1.0-b2](https://github.com/cartesia-ai/cartesia-python/compare/v3.1.0-b1...v3.1.0-b2)

### Bug Fixes

* **stt:** add back missing export ([0826925](https://github.com/cartesia-ai/cartesia-python/commit/0826925da84ec0867df8971051814944a83558c3))
* **stt:** make stt an initialism ([b897fa5](https://github.com/cartesia-ai/cartesia-python/commit/b897fa5a9d197e4b876a28e5288393f9cc76e643))
* **tts:** tts.websocket() can send continue_=True ([57e1e10](https://github.com/cartesia-ai/cartesia-python/commit/57e1e1039f65cf2bbf78b344dac11b1a9220d006))


### Chores

* **api:** cleanup deprecation warnings ([66202c2](https://github.com/cartesia-ai/cartesia-python/commit/66202c2bdde07d97e4517bf4d2f4a05210cb0320))
* **lib:** delete random keep file ([2e4da18](https://github.com/cartesia-ai/cartesia-python/commit/2e4da18f2ffc5735c3ef990a114a37007e3b9822))
* **manual:** cleanup exports ([dab06b2](https://github.com/cartesia-ai/cartesia-python/commit/dab06b286cd8ccfe9391ee06c0565a030d5d2989))
* **tts:** rename context manager to contexts ws ([bc0abb9](https://github.com/cartesia-ai/cartesia-python/commit/bc0abb9d9e80f647b905d2fc20c020e4dd15540b))


### Refactors

* **tts:** remove deprecated exports that are confusing ([1ce6132](https://github.com/cartesia-ai/cartesia-python/commit/1ce6132491cb3d6c6990d0bad325c65104a310e0))

## 3.1.0-b1 (2026-05-01)

Full Changelog: [v3.0.2...v3.1.0-b1](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.2...v3.1.0-b1)

### Features

* **api:** backward compatible schemas ([9e85cb2](https://github.com/cartesia-ai/cartesia-python/commit/9e85cb24fdb5f39cdfc41c6697bae5e76c3263d0))
* **api:** improve sse support ([98575ff](https://github.com/cartesia-ai/cartesia-python/commit/98575fffaabb391ed63dd75f677dcbf4c6737b20))
* **api:** mintlify examples ([fe0ecaf](https://github.com/cartesia-ai/cartesia-python/commit/fe0ecaf04c76d9282459232ae45f56c86d2c3a06))
* **client:** add event handler implementation for websockets ([5e3a491](https://github.com/cartesia-ai/cartesia-python/commit/5e3a491ef5164122c6e7bfc6ca4c6059f3bbb7b3))
* **client:** allow enqueuing to websockets even when not connected ([118133e](https://github.com/cartesia-ai/cartesia-python/commit/118133edc365bedc12e0fe099211d0c534b764d5))
* **client:** support reconnection in websockets ([6558a0d](https://github.com/cartesia-ai/cartesia-python/commit/6558a0df09ce20961096d37673bd5cd7f5f6201e))
* **client:** support sending raw data over websockets ([a127d78](https://github.com/cartesia-ai/cartesia-python/commit/a127d78351affcd13fde5be2d09f618aabe62a85))
* **internal:** implement indices array format for query and form serialization ([4c876b3](https://github.com/cartesia-ai/cartesia-python/commit/4c876b34329adf46151caafff1e145ff98b4bd56))
* support setting headers via env ([05acb32](https://github.com/cartesia-ai/cartesia-python/commit/05acb32d3a331f4786b5e5ac7bf1a4136d931708))
* **tts:** create_context_manager ([dd83e40](https://github.com/cartesia-ai/cartesia-python/commit/dd83e403944420783a37b655a35521e28802123b))
* **tts:** generate_ws ([15bbccf](https://github.com/cartesia-ai/cartesia-python/commit/15bbccfdd2c863459acce6f93cfb7999ec09a4ee))
* **tts:** generate_ws ([c727c8a](https://github.com/cartesia-ai/cartesia-python/commit/c727c8ac67c4a1848b9329aac2053300449f1e4e))


### Bug Fixes

* **api:** make backward compatible ([e1e739c](https://github.com/cartesia-ai/cartesia-python/commit/e1e739c750266bf8052ef32a38acd1378a06c44a))
* **api:** make backward compatible ([eba2328](https://github.com/cartesia-ai/cartesia-python/commit/eba23287ee12801e2e75704eb9a740a18dcb2940))
* **api:** TTS WebSockets require context_id ([dbccae8](https://github.com/cartesia-ai/cartesia-python/commit/dbccae8b1ef3cb13845c1f16aa69ffdeef7dff20))
* **api:** WebSocket Error Response should have fewer required properties ([2ab3768](https://github.com/cartesia-ai/cartesia-python/commit/2ab37684d69853c4b382ea240253ea1d53b5cb3f))
* **client:** preserve hardcoded query params when merging with user params ([07061f5](https://github.com/cartesia-ai/cartesia-python/commit/07061f505d53b46726d27c00a0fff7828660a8c9))
* **deps:** bump minimum typing-extensions version ([2960fb8](https://github.com/cartesia-ai/cartesia-python/commit/2960fb89caa77198a066b719c1d9ab45aed87cd4))
* ensure file data are only sent as 1 parameter ([63c9488](https://github.com/cartesia-ai/cartesia-python/commit/63c9488f6cf31e48200d488c835270034a45c82d))
* **manual:** lint ([e6666c0](https://github.com/cartesia-ai/cartesia-python/commit/e6666c053c14347405f24df08ecdc6063cc08d0d))
* **manual:** release fixes ([d58b0ee](https://github.com/cartesia-ai/cartesia-python/commit/d58b0ee37239be8c298232b1a1ab63744fb86bdf))
* **pydantic:** do not pass `by_alias` unless set ([b3dad90](https://github.com/cartesia-ai/cartesia-python/commit/b3dad90688ca0137b710db375aeccb0821ff0e11))
* sanitize endpoint path params ([d0dfe8f](https://github.com/cartesia-ai/cartesia-python/commit/d0dfe8fa4d1bdffa9e095e952f31d3af8582ffcb))
* **tts:** Fix errors relating to context_id incorrectly being optional ([8f9461a](https://github.com/cartesia-ai/cartesia-python/commit/8f9461a7b105d1caa5592da9bb1cc395109d806b))
* **tts:** WebsocketResponse.Error ([56438a0](https://github.com/cartesia-ai/cartesia-python/commit/56438a04891d1657725a61cd2eb504624381a469))
* use correct field name format for multipart file arrays ([d4e2141](https://github.com/cartesia-ai/cartesia-python/commit/d4e21413211827b8c771aced0a543d0b4a6b86e9))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([7e8eb23](https://github.com/cartesia-ai/cartesia-python/commit/7e8eb2353ac29c965218f712e9feb05f948c7881))


### Chores

* **api:** migrate to cartesia-version 2026-03-01 ([a59bd05](https://github.com/cartesia-ai/cartesia-python/commit/a59bd05c1c653106cb06cf55d479e034baa1dc6b))
* **ci:** bump uv version ([de7662b](https://github.com/cartesia-ai/cartesia-python/commit/de7662b1ebe760245aa1200de03ff9789bbac088))
* **ci:** remove release-doctor workflow ([441755f](https://github.com/cartesia-ai/cartesia-python/commit/441755f19582602d2e6163225fdc1ffcdab8a11b))
* **ci:** skip lint on metadata-only changes ([fe9f0c9](https://github.com/cartesia-ai/cartesia-python/commit/fe9f0c951474d8cb0e915bd924fd708a1a08b4bd))
* **ci:** skip uploading artifacts on stainless-internal branches ([9f6be90](https://github.com/cartesia-ai/cartesia-python/commit/9f6be90e10b6a7f67ad1660ad9d5b2a3c3b8b4a3))
* **internal:** add request options to SSE classes ([fa68332](https://github.com/cartesia-ai/cartesia-python/commit/fa68332613bd5ce851ee0ad7f8505ca10dbb0f71))
* **internal:** make `test_proxy_environment_variables` more resilient ([fe46748](https://github.com/cartesia-ai/cartesia-python/commit/fe4674821c9111dbc1b69b467f454284a0771175))
* **internal:** make `test_proxy_environment_variables` more resilient to env ([46ed179](https://github.com/cartesia-ai/cartesia-python/commit/46ed179c8c80f890263cf84177fad0fe1d911a65))
* **internal:** more robust bootstrap script ([2628482](https://github.com/cartesia-ai/cartesia-python/commit/2628482d8376d30e5aabf9b7b085c3154ae82ce1))
* **internal:** reformat pyproject.toml ([d4c875f](https://github.com/cartesia-ai/cartesia-python/commit/d4c875f6a5a6306ef38a9d1843603dcd4ea8a11f))
* **internal:** tweak CI branches ([9dfe6d2](https://github.com/cartesia-ai/cartesia-python/commit/9dfe6d2a5ca5c911ccbf61faac50403601007086))
* **internal:** update gitignore ([823c4ae](https://github.com/cartesia-ai/cartesia-python/commit/823c4aeb184f06b9170683f7371cbe0d047b7a8e))
* **internal:** version bump ([b16a3e8](https://github.com/cartesia-ai/cartesia-python/commit/b16a3e8f23202bf2e8e56a2811f0a7c2cd0a6405))
* **internal:** version bump ([aa1f88f](https://github.com/cartesia-ai/cartesia-python/commit/aa1f88fb72bb4b6937309880cc22a5bc8286b893))
* **manual:** update readme and make websocket error backward compatible ([44b8f32](https://github.com/cartesia-ai/cartesia-python/commit/44b8f3261ef52e7b8ac839184d2289840a20ba0b))
* match http protocol with ws protocol instead of wss ([cf9da80](https://github.com/cartesia-ai/cartesia-python/commit/cf9da80a214539a0dd24bb3ca7f3cde70d9cfbbd))
* **tts:** add more descriptions ([b1cf472](https://github.com/cartesia-ai/cartesia-python/commit/b1cf472ada9b0114224cb28dfe61a1ddda8e6dd3))
* **tts:** update migrating ([75073b1](https://github.com/cartesia-ai/cartesia-python/commit/75073b1afe76058ba50edde37f7b875425050b06))
* update placeholder string ([03b3ef8](https://github.com/cartesia-ai/cartesia-python/commit/03b3ef85166eabeff9f6d57a15bd72da2608da61))
* use proper capitalization for WebSockets ([9f28746](https://github.com/cartesia-ai/cartesia-python/commit/9f287461922d07f23a4a25ad0710c4d84fb8c5c7))

## 3.0.2 (2026-02-26)

Full Changelog: [v3.0.1...v3.0.2](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.1...v3.0.2)

### Features

* open unions for generation config ([#74](https://github.com/cartesia-ai/cartesia-python/issues/74)) ([296b0fa](https://github.com/cartesia-ai/cartesia-python/commit/296b0faae9ca90c8dc3497cc46ec817babcf1d5f))

## 3.0.1 (2026-02-23)

Full Changelog: [v3.0.0...v3.0.1](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0...v3.0.1)

### Features

* **api:** update headline example ([fb14a78](https://github.com/cartesia-ai/cartesia-python/commit/fb14a78923cd146cb1dcb20765fc7cce0392010a))


### Bug Fixes

* correctly route events to concurrent contexts ([#73](https://github.com/cartesia-ai/cartesia-python/issues/73)) ([49406e6](https://github.com/cartesia-ai/cartesia-python/commit/49406e6f10bf4a027059637b9e5dec14c8dccad7))


### Chores

* Fix lint ([3f6a0cc](https://github.com/cartesia-ai/cartesia-python/commit/3f6a0cc57350a092f577207041080b28d20ea2bc))
* fix lints and update headline examples ([#72](https://github.com/cartesia-ai/cartesia-python/issues/72)) ([0d37a8b](https://github.com/cartesia-ai/cartesia-python/commit/0d37a8bb16a93bc0f2e6af8e5f1e9d2d38f50a1d))
* format all `api.md` files ([680d8eb](https://github.com/cartesia-ai/cartesia-python/commit/680d8eb0a58b33e2915d76bcbc0f3231874ce2e3))
* **internal:** fix lint error on Python 3.14 ([b2eae65](https://github.com/cartesia-ai/cartesia-python/commit/b2eae650b8eccaea275308a668930d4cd54a8f7a))
* **internal:** remove mock server code ([af0d52a](https://github.com/cartesia-ai/cartesia-python/commit/af0d52a9a467db4b6e516884591d0b92b189517f))
* update mock server docs ([875bf82](https://github.com/cartesia-ai/cartesia-python/commit/875bf82754e7dd62e626d15987d436e7d4fb502c))

## 3.0.0 (2026-02-09)

Full Changelog: [v3.0.0-beta16...v3.0.0](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta16...v3.0.0)

## 3.0.0-beta16 (2026-02-09)

Full Changelog: [v3.0.0-beta15...v3.0.0-beta16](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta15...v3.0.0-beta16)

### Chores

* **internal:** bump dependencies ([0e640cb](https://github.com/cartesia-ai/cartesia-python/commit/0e640cbbd1046a10f89f88826d8e422c794d3ebe))

## 3.0.0-beta15 (2026-02-06)

Full Changelog: [v3.0.0-beta14...v3.0.0-beta15](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta14...v3.0.0-beta15)

### Features

* **api:** add flush_id to chunks response and binary response to voice changer ([4f32dc7](https://github.com/cartesia-ai/cartesia-python/commit/4f32dc77e41aa2d895f9ddcb2c8962d7d26339bb))
* **api:** inline websocketresponse type definitions ([026c079](https://github.com/cartesia-ai/cartesia-python/commit/026c079291ab5ffe53930cf95a39c705a75c7268))

## 3.0.0-beta14 (2026-02-05)

Full Changelog: [v3.0.0-beta13...v3.0.0-beta14](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta13...v3.0.0-beta14)

### Features

* **api:** group infill output_format ([a97639e](https://github.com/cartesia-ai/cartesia-python/commit/a97639e4aa45fd1bf716f46c0a1fae526d9e3a8b))
* **api:** infill output_format ([0fa69a6](https://github.com/cartesia-ai/cartesia-python/commit/0fa69a6693b092a7af4f14d2a04f10323338836e))

## 3.0.0-beta13 (2026-02-04)

Full Changelog: [v3.0.0-beta12...v3.0.0-beta13](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta12...v3.0.0-beta13)

### Features

* **api:** infill response ([09d2856](https://github.com/cartesia-ai/cartesia-python/commit/09d28561b638e985063fba4d9f2df4adb4c83d19))
* **api:** move infill and websocket_connect ([50e2649](https://github.com/cartesia-ai/cartesia-python/commit/50e264941f4e8b1df3dddd8b67ce1fa51fd46cfd))


### Chores

* **ci:** add missing environment ([d2698b2](https://github.com/cartesia-ai/cartesia-python/commit/d2698b2941eea02b200b3ceb37356349bddbfa8e))

## 3.0.0-beta12 (2026-02-03)

Full Changelog: [v3.0.0-beta11...v3.0.0-beta12](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta11...v3.0.0-beta12)

### Chores

* update SDK settings ([9269ed5](https://github.com/cartesia-ai/cartesia-python/commit/9269ed58cf7cfcb973100b06b72d08547c9955e3))
* update SDK settings ([e25b110](https://github.com/cartesia-ai/cartesia-python/commit/e25b1107d3f19041b15ecd4a5545ee37a8066d8f))

## 3.0.0-beta11 (2026-02-02)

Full Changelog: [v3.0.0-beta10...v3.0.0-beta11](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta10...v3.0.0-beta11)

### Features

* **api:** update api version ([47f7aac](https://github.com/cartesia-ai/cartesia-python/commit/47f7aac8e3b913d29d876022836097a27eed72cb))
* **api:** update python edition & auth method ([17c2071](https://github.com/cartesia-ai/cartesia-python/commit/17c20715ce811bf2ac296d378cb724aab5e3879c))
* **client:** add custom JSON encoder for extended type support ([9095b76](https://github.com/cartesia-ai/cartesia-python/commit/9095b7646415e0aebc1bfca83e68de2c6a4ad293))

## 3.0.0-beta10 (2026-01-27)

Full Changelog: [v3.0.0-beta9...v3.0.0-beta10](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta9...v3.0.0-beta10)

### Features

* **api:** update release environment ([ff6c335](https://github.com/cartesia-ai/cartesia-python/commit/ff6c33500d3534cf552ad272ffb6ae9c5d13e81f))

## 3.0.0-beta9 (2026-01-27)

Full Changelog: [v3.0.0-beta8...v3.0.0-beta9](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta8...v3.0.0-beta9)

### Chores

* update SDK settings ([a6924d7](https://github.com/cartesia-ai/cartesia-python/commit/a6924d73f6661c31a8587638294e835adc334d2a))

## 3.0.0-beta8 (2026-01-26)

Full Changelog: [v3.0.0-beta7...v3.0.0-beta8](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta7...v3.0.0-beta8)

### Features

* **api:** update pypi auth_method ([d66842c](https://github.com/cartesia-ai/cartesia-python/commit/d66842c302cfedc0799cf63621def01dc0b55fd2))

## 3.0.0-beta7 (2026-01-26)

Full Changelog: [v3.0.0-beta6...v3.0.0-beta7](https://github.com/cartesia-ai/cartesia-python/compare/v3.0.0-beta6...v3.0.0-beta7)

### Features

* Alpha Release of v2 Python SDK ([#20](https://github.com/cartesia-ai/cartesia-python/issues/20)) ([0951eb6](https://github.com/cartesia-ai/cartesia-python/commit/0951eb63d7a00573d2ff7b75a59712d735e43b49))
* **api:** add release environment ([f25d3fc](https://github.com/cartesia-ai/cartesia-python/commit/f25d3fc080b00753d414e408c1084e18e06ede7a))


### Bug Fixes

* Update `WebSocketTtsOutput` class to include `PhonemeTimestamps` ([#28](https://github.com/cartesia-ai/cartesia-python/issues/28)) ([6fe7603](https://github.com/cartesia-ai/cartesia-python/commit/6fe7603e8a5df5914d85d205a8b5320eb451a9f0))


### Chores

* sync repo ([35649ed](https://github.com/cartesia-ai/cartesia-python/commit/35649ed51fb9de699db06c98ff9e4d28f333aaca))
* update SDK settings ([bbe3fcc](https://github.com/cartesia-ai/cartesia-python/commit/bbe3fcc8df70d08ef8b50ea0434603204fdaced5))

## 3.0.0-beta6 (2026-01-23)

Full Changelog: [v3.0.0-beta5...v3.0.0-beta6](https://github.com/cartesia-ai/cartesia-python-internal/compare/v3.0.0-beta5...v3.0.0-beta6)

### Features

* **api:** remove -&gt; delete ([744cf2e](https://github.com/cartesia-ai/cartesia-python-internal/commit/744cf2ecdfb21c772651db75de7e25e72e4a7384))


### Chores

* **ci:** upgrade `actions/github-script` ([2ba5b4c](https://github.com/cartesia-ai/cartesia-python-internal/commit/2ba5b4ccbaa38a6534bde9a776e48c628d7bd6a9))

## 3.0.0-beta5 (2026-01-21)

Full Changelog: [v3.0.0-beta4...v3.0.0-beta5](https://github.com/cartesia-ai/cartesia-python-internal/compare/v3.0.0-beta4...v3.0.0-beta5)

### Features

* **api:** delete -&gt; remove ([3ef5c29](https://github.com/cartesia-ai/cartesia-python-internal/commit/3ef5c29593701479457cd562c17fb7ed37ce3d2e))

## 3.0.0-beta4 (2026-01-20)

Full Changelog: [v3.0.0-beta3...v3.0.0-beta4](https://github.com/cartesia-ai/cartesia-python-internal/compare/v3.0.0-beta3...v3.0.0-beta4)

### Features

* **api:** binary response types ([5348705](https://github.com/cartesia-ai/cartesia-python-internal/commit/53487050c110e62dbe03b54946c349511dbabe1b))
* **api:** voice changer response ([57e9e99](https://github.com/cartesia-ai/cartesia-python-internal/commit/57e9e99f97e54ef835ed9e6e558c30646b3bc55b))


### Chores

* **internal:** update `actions/checkout` version ([cb6890f](https://github.com/cartesia-ai/cartesia-python-internal/commit/cb6890fe8a349c21c3a8b82ab5bb339819d09b32))

## 3.0.0-beta3 (2026-01-13)

Full Changelog: [v3.0.0-beta2...v3.0.0-beta3](https://github.com/cartesia-ai/cartesia-python-internal/compare/v3.0.0-beta2...v3.0.0-beta3)

### Features

* **api:** add generation_config and generation_request to types export ([d3cfbce](https://github.com/cartesia-ai/cartesia-python-internal/commit/d3cfbce53a601e85240555e18f5d55454ecb0b97))
* **api:** fix list/get uri mismatch ([29943e4](https://github.com/cartesia-ai/cartesia-python-internal/commit/29943e41acea6717909bb03425048694736f4812))
* **api:** fix readme ([65c864c](https://github.com/cartesia-ai/cartesia-python-internal/commit/65c864cf4911c51df954c6bc18a8916022ba29bd))
* **api:** move connect into tts ([76b0d68](https://github.com/cartesia-ai/cartesia-python-internal/commit/76b0d681e5dc871d16e3eb1a44de7440415185a3))
* **api:** sync openapi spec ([6c2f42c](https://github.com/cartesia-ai/cartesia-python-internal/commit/6c2f42c692f40d230cfa10ee6fc4dc55433e04a7))
* **api:** use /voices for default example ([d42759e](https://github.com/cartesia-ai/cartesia-python-internal/commit/d42759e19c31682a80dc7f558429fceb17b9f062))
* **client:** add support for binary request streaming ([63ac0ec](https://github.com/cartesia-ai/cartesia-python-internal/commit/63ac0ec9187b54fe038c8d77ce8aff07ddc32a45))


### Bug Fixes

* **client:** loosen auth header validation ([7aeb0a2](https://github.com/cartesia-ai/cartesia-python-internal/commit/7aeb0a20869c4f61f3c03346f13fab6b1dcfef00))
* ensure streams are always closed ([1dc691f](https://github.com/cartesia-ai/cartesia-python-internal/commit/1dc691f4f63e7b8c110f1fde7a56300d588a0396))
* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([4ea04f6](https://github.com/cartesia-ai/cartesia-python-internal/commit/4ea04f615e7775fa3418ad8434696cf173383d37))
* use async_to_httpx_files in patch method ([801ca43](https://github.com/cartesia-ai/cartesia-python-internal/commit/801ca43ba9e4a93f86a9638156576bf553f85880))


### Chores

* add missing docstrings ([62c55c3](https://github.com/cartesia-ai/cartesia-python-internal/commit/62c55c3ddc4a69f14140abcbbf7ff1cb84acc837))
* **deps:** mypy 1.18.1 has a regression, pin to 1.17 ([cf6688f](https://github.com/cartesia-ai/cartesia-python-internal/commit/cf6688f0bcd22038de2912ae5891e29c9e015ac5))
* **internal:** add `--fix` argument to lint script ([344ac4b](https://github.com/cartesia-ai/cartesia-python-internal/commit/344ac4bb3154f81320fc40675da2ac9f48cbdbd7))
* **internal:** add missing files argument to base client ([af70c56](https://github.com/cartesia-ai/cartesia-python-internal/commit/af70c56d7aacc50c91c0866d088135ba2667bd06))
* **internal:** codegen related update ([e91ee82](https://github.com/cartesia-ai/cartesia-python-internal/commit/e91ee82d65e1c2a79d50dd86bd717a41e7c95edb))
* **internal:** codegen related update ([46b0701](https://github.com/cartesia-ai/cartesia-python-internal/commit/46b07017153e32ffb1ec9563f95577abb83ba5d5))
* **internal:** update docstring ([32b912c](https://github.com/cartesia-ai/cartesia-python-internal/commit/32b912c6814ffe7a253ed9d3b9826b4e6563f79e))
* speedup initial import ([fe997cc](https://github.com/cartesia-ai/cartesia-python-internal/commit/fe997cc94f591437efc902d0dee59b3d63aa25bf))
* update lockfile ([686915d](https://github.com/cartesia-ai/cartesia-python-internal/commit/686915dc2a61e5c4fbd58d6d9d380bb62f1627fb))

## 3.0.0-beta2 (2025-11-26)

Full Changelog: [v3.0.0-beta1...v3.0.0-beta2](https://github.com/cartesia-ai/cartesia-python-internal/compare/v3.0.0-beta1...v3.0.0-beta2)

### Features

* **api:** ws allOf updates ([c78ddd1](https://github.com/cartesia-ai/cartesia-python-internal/commit/c78ddd12ec361d47bead122d0ab0d4e9b0f8fa74))
* backcompat changes: ([d00c424](https://github.com/cartesia-ai/cartesia-python-internal/commit/d00c4249d0a86c8f7e121711ac57b856726ef808))


### Chores

* add Python 3.14 classifier and testing ([e4e100c](https://github.com/cartesia-ai/cartesia-python-internal/commit/e4e100c2fc32cbfa409423fba4b9f1a3e48910ee))

## 3.0.0-beta1 (2025-11-20)

Full Changelog: [v0.0.1...v3.0.0-beta1](https://github.com/cartesia-ai/cartesia-python-internal/compare/v0.0.1...v3.0.0-beta1)

### Features

* Alpha Release of v2 Python SDK ([#20](https://github.com/cartesia-ai/cartesia-python-internal/issues/20)) ([0951eb6](https://github.com/cartesia-ai/cartesia-python-internal/commit/0951eb63d7a00573d2ff7b75a59712d735e43b49))


### Bug Fixes

* Update `WebSocketTtsOutput` class to include `PhonemeTimestamps` ([#28](https://github.com/cartesia-ai/cartesia-python-internal/issues/28)) ([6fe7603](https://github.com/cartesia-ai/cartesia-python-internal/commit/6fe7603e8a5df5914d85d205a8b5320eb451a9f0))


### Chores

* sync repo ([c75dfb2](https://github.com/cartesia-ai/cartesia-python-internal/commit/c75dfb287671a681b4bb6576606d5dde9effdaa9))
* update SDK settings ([eb253d7](https://github.com/cartesia-ai/cartesia-python-internal/commit/eb253d7503c5d86860337f73cd3d9b058c67f45c))
* update SDK settings ([e404afa](https://github.com/cartesia-ai/cartesia-python-internal/commit/e404afa3e3bfa263868ff01c4fbf0dccf4d74d6e))

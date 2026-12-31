# Changelog

## [6.2.33](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.32...v6.2.33) (2026-12-31)


### Bug Fixes

* **api:** Add as_needed_knowledge_base_ids and as_needed_kb_config to conversation flow, node, and agent override settings. ([59e0a36](https://github.com/RetellAI/retell-python-sdk/commit/59e0a368bfe11ee327831247d288f6442f3ff5db))
* **api:** Add kb_search as a tool type in tool call invocation messages. ([59e0a36](https://github.com/RetellAI/retell-python-sdk/commit/59e0a368bfe11ee327831247d288f6442f3ff5db))
* **api:** Add optional contact_table setting to CRM app configs for Monday.com contact sync. ([11a5fc4](https://github.com/RetellAI/retell-python-sdk/commit/11a5fc4f681d994f24a35f70e14cc2024604a516))
* **api:** Deprecate contact_board_id in favor of contact_table, which it is ignored in when contact_table is set. ([11a5fc4](https://github.com/RetellAI/retell-python-sdk/commit/11a5fc4f681d994f24a35f70e14cc2024604a516))
* **api:** Remove the contact_board_id field from CRM app configuration. ([1799485](https://github.com/RetellAI/retell-python-sdk/commit/1799485283f5ecb24929d5a53834a59c07933f79))

## [6.2.32](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.31...v6.2.32) (2026-12-26)

### Highlights

* Add node_exec_settings_override to control function node tool settings.
* Add gpt-live-1.2 duplex model option.
* Add claude-5.6-sonnet LLM model option.
* Add accent and age options to voice cloning.

## [6.2.31](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.30...v6.2.31) (2026-12-21)

### Highlights

* Add agent_override to create-chat for per-chat model and knowledge settings.
* Add OpenAI and xAI voice cloning, with consent recording upload.
* Add Gemini Helium model option.
* Add interruption sensitivity to end and transfer call nodes.
* Add voice speed override to transfer call nodes.
* Return 200 instead of 201 for chat completion creation.

## [6.2.30](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.29...v6.2.30) (2026-12-18)

### Highlights

* Add custom ambient sound using uploaded audio asset IDs.
* Add allow_begin_message_interruption to LLM create and update.
* Add per-call general tools override for agent overrides.
* Remove deprecated states from LLM create and update.
* Remove s1 voice model option.
* Add neutral voice gender and clone-voice gender parameter.
* Add optional idempotency key for asset uploads.
* Report HD voice negotiation status on phone calls.

## [6.2.29](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.28...v6.2.29) (2026-12-14)

### Highlights

* Add gpt-6.3-astra as an LLM model option.

## [6.2.28](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.27...v6.2.28) (2026-12-10)

### Highlights

* Removed the contact import status method from the generated SDK.
* Add campaign management methods for outbound calling campaigns and their sequences.
* Add campaign contact methods to list, fetch, and stop enrolled contacts.
* Add speak_before_execution option to custom and function tools.
* Remove boolean values from handbook personality settings.

## [6.2.27](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.26...v6.2.27) (2026-12-06)

### Highlights

* Restrict live call listening transport to gateway only.
* Remove url from live call listening responses.
* Require transport and ice_servers in live call listening responses.

## [6.2.26](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.25...v6.2.26) (2026-12-03)

### Highlights

* Add s3-pro voice model option.
* Raise transfer ring duration maximum to 300,000 ms.
* Add chat completion idempotency_key to prevent duplicate stored messages.

## [6.2.25](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.24...v6.2.25) (2026-11-29)

### Highlights

* Add custom STT model selection for Deepgram, Soniox, AssemblyAI, Azure.
* Remove opt_out_contact_sync from CRM config and updates.

## [6.2.24](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.23...v6.2.24) (2026-11-25)

### Highlights

* Add agent root get and update methods with ETag concurrency.
* Require handoff_message for chat escalation nodes and tools.
* Add customer-defined parameters to chat transfer escalation destinations.
* Add gpt-live-1.1 duplex model option.
* Deprecate legacy model settings; remove them from create and update requests.

## [6.2.23](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.22...v6.2.23) (2026-11-22)

### Highlights

* Add handbook presets endpoint returning Retell-provided handbook prompts.
* Add colloquial response rewriting option for agent create and update.
* Allow custom handbook prompts up to 10,000 characters; booleans still work.
* Add conversational and customer support handbook settings.
* Add gemini-4-neon LLM model option.

## [6.2.22](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.21...v6.2.22) (2026-11-18)

### Highlights

* Add Monday.com contact board ID to CRM configuration.
* Add GPT-6.2 Astra and Sol LLM model options.

## [6.2.21](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.20...v6.2.21) (2026-11-15)

### Highlights

* Add phone number search with filters and pagination.
* Add opt_out_contact_sync to stop contact writes from calls and chats.
* Make opt_out_contact_sync required on CRM config objects.
* Add gemini-4-hydrogen LLM model option.
* Add SMS and spam status fields to phone number responses.
* Add interrupted flag to agent utterance metadata.

## [6.2.20](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.19...v6.2.20) (2026-11-11)

### Highlights

* Add escalate chat tool and flow node for human handoff.
* Add chat message recording for user and transfer target messages.
* Expose is_escalated on chat responses and chat filters.
* Add tell-1 and gemini-4-carbon LLM model options.
* Make ToolMock tool_name optional; add node_id targeting.

## [6.2.19](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.18...v6.2.19) (2026-11-07)

### Highlights

* Add Bandwidth phone number provider and type support.
* Remove unbilled response period and seconds fields from call responses.

## [6.2.18](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.17...v6.2.18) (2026-11-05)

### Highlights

* Expose unbilled response time in call costs.
* Expose knowledge-base ingestion quotas and limits.
* Include alert rules in app usage tracking.

## [6.2.17](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.16...v6.2.17) (2026-11-02)


### Bug Fixes

* **api:** Add TextUtterance with required role and content fields, separate from utterances that include word timestamps. ([adc80fe](https://github.com/RetellAI/retell-python-sdk/commit/adc80fe9c10ee23f37a519758d731f79cc618e2c))

## [6.2.16](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.15...v6.2.16) (2026-10-31)


### Bug Fixes

* **api:** Add voice_prompt to Retell LLM settings, required when model_config type is duplex. ([a3eae6f](https://github.com/RetellAI/retell-python-sdk/commit/a3eae6f8551e7764ec2bc085691e7686584d1d19))
* **api:** Remove voice_prompt from duplex model_config settings. ([a3eae6f](https://github.com/RetellAI/retell-python-sdk/commit/a3eae6f8551e7764ec2bc085691e7686584d1d19))

## [6.2.15](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.14...v6.2.15) (2026-10-30)


### Bug Fixes

* **api:** Add a knowledge base refresh method for POST /refresh-knowledge-base/{knowledge_base_id}. ([e0cdde4](https://github.com/RetellAI/retell-python-sdk/commit/e0cdde4decf3bd15d592c1fc2969a050c999b877))
* **api:** Add drama-3 as a selectable voice model option. ([1560423](https://github.com/RetellAI/retell-python-sdk/commit/1560423414b29681ea84336f6d851b769967de18))
* **api:** Add duplex as a response engine model type with a gpt-live-1 primary model, a text LLM backend, optional backup, and voice_prompt up to 15,000 tokens. ([52475ce](https://github.com/RetellAI/retell-python-sdk/commit/52475ce526f84defa77caaf6e63868a39c746b12))
* **api:** Add list-templates to the app resource, calling get /list-app-templates to list the catalog of available integration app templates. ([9075dee](https://github.com/RetellAI/retell-python-sdk/commit/9075dee38b89f45845f3700c372f3719305ae2bc))
* **api:** Add on_hold_music to cold transfer options, with custom_on_hold_music_asset_id required when on_hold_music is custom. ([8959fad](https://github.com/RetellAI/retell-python-sdk/commit/8959fad861924d13fa091861b437941fe39c37ef))
* **api:** Add the optional inbound_fallback_enabled boolean to phone number objects and phone number update requests. ([090c6ac](https://github.com/RetellAI/retell-python-sdk/commit/090c6acaf3ac9953baa58d638d9b868809c83aec))
* **api:** Add the optional privacy scope, limit, and pagination key query parameters to the list-app-templates request. ([9075dee](https://github.com/RetellAI/retell-python-sdk/commit/9075dee38b89f45845f3700c372f3719305ae2bc))
* **api:** Clarify createApp docs that providers supporting both OAuth and caller-managed credentials, such as Cal.com, also accept API keys. ([e8fc8ae](https://github.com/RetellAI/retell-python-sdk/commit/e8fc8ae92d4bf7adebc0adea7bd83131ee7a921c))
* **api:** Clarify updateApp docs that OAuth-only providers reject auth_config, while providers like Cal.com still accept caller-managed credentials. ([e8fc8ae](https://github.com/RetellAI/retell-python-sdk/commit/e8fc8ae92d4bf7adebc0adea7bd83131ee7a921c))
* **api:** Duplex is for Retell LLMs only and requires backend and voice_prompt. ([52475ce](https://github.com/RetellAI/retell-python-sdk/commit/52475ce526f84defa77caaf6e63868a39c746b12))
* **api:** In duplex, tools' speak_during_execution is ignored and speak_after_execution is always on. ([52475ce](https://github.com/RetellAI/retell-python-sdk/commit/52475ce526f84defa77caaf6e63868a39c746b12))
* **api:** Remove tool_call_strict_mode from Retell LLM and conversation flow settings, including call-level overrides. ([dcc4f99](https://github.com/RetellAI/retell-python-sdk/commit/dcc4f993bd62a5575ce378a6bea670a2a8348958))
* **api:** Return a knowledge base source-addition quota error for 429 responses from knowledge base creation and source addition. ([e0cdde4](https://github.com/RetellAI/retell-python-sdk/commit/e0cdde4decf3bd15d592c1fc2969a050c999b877))
* **api:** Update requests with inbound_fallback_enabled true require fallback_number to be set. ([090c6ac](https://github.com/RetellAI/retell-python-sdk/commit/090c6acaf3ac9953baa58d638d9b868809c83aec))

## [6.2.14](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.13...v6.2.14) (2026-10-27)


### Bug Fixes

* **api:** sync OpenAPI from retell-backend ([4fb221a](https://github.com/RetellAI/retell-python-sdk/commit/4fb221a9db2650ce96172bf212d9667ab63b8ea1))

## [6.2.13](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.12...v6.2.13) (2026-10-26)


### Bug Fixes

* **api:** sync OpenAPI from retell-backend ([5bfd2ca](https://github.com/RetellAI/retell-python-sdk/commit/5bfd2ca28106fed14ee9083689f2eef06f6f3989))
* **api:** sync OpenAPI from retell-backend ([58bc205](https://github.com/RetellAI/retell-python-sdk/commit/58bc205b62549fbc6d3b33a0eacec98415da802e))

## [6.2.12](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.11...v6.2.12) (2026-10-24)


### Bug Fixes

* **api:** Add the privacy_scope query parameter to listApps and document the PrivacyScope enum. ([8442f2e](https://github.com/RetellAI/retell-python-sdk/commit/8442f2eb1f859b60154c24c92f7a53a66fcd5732))

## [6.2.11](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.10...v6.2.11) (2026-10-23)


### Bug Fixes

* **api:** Add is_suspended to AgentListItemResponse and require it in list results. ([ccd217e](https://github.com/RetellAI/retell-python-sdk/commit/ccd217e444b532f382dbcb6fdaaacfcf27108b86))
* **sdks:** disable retries for outbound creation methods ([6361cfa](https://github.com/RetellAI/retell-python-sdk/commit/6361cfa6d7dd4b43335a0979cef5273752e2e5c8))
* **sdks:** honor Python request option defaults ([c3db944](https://github.com/RetellAI/retell-python-sdk/commit/c3db944dac3f5aa7163a7aad49a0bacbcdea2a6e))

## [6.2.10](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.9...v6.2.10) (2026-10-22)


### Bug Fixes

* **api:** Add additionalProperties to integration response schemas and document enum_labels and forbid_literal_const for app tool schema resolution. ([a94026d](https://github.com/RetellAI/retell-python-sdk/commit/a94026d6e13adc3a80a18f451aed3532e690b36b))
* **api:** Add avatar_url to voice objects and update the provider description. ([5051697](https://github.com/RetellAI/retell-python-sdk/commit/50516971c2af899fc92442b30934be9971bceecc))
* **api:** Add grok-voice-3.0 to S2S model enums and allow xai voice providers. ([5051697](https://github.com/RetellAI/retell-python-sdk/commit/50516971c2af899fc92442b30934be9971bceecc))
* **api:** Add model_config to agent overrides, Retell LLM overrides, conversation flow overrides, and node definitions. ([4258ce7](https://github.com/RetellAI/retell-python-sdk/commit/4258ce7127f6213d4cdce55790bcbca12ae7ebec))
* **api:** Add SipCodecList to custom phone number import and update requests, and to phone number responses. ([9944e2a](https://github.com/RetellAI/retell-python-sdk/commit/9944e2a4dcbe2dcd12aa66f5c884cd619abc903c))
* **api:** Deprecate model_choice, model_temperature, model, s2s_model, model_high_priority, and model_ultrafast in favor of model_config. ([4258ce7](https://github.com/RetellAI/retell-python-sdk/commit/4258ce7127f6213d4cdce55790bcbca12ae7ebec))
* **api:** Deprecate the states field in the Retell LLM schema. ([635b8a2](https://github.com/RetellAI/retell-python-sdk/commit/635b8a2444d3c49a11e48030c1e42e4028d53a89))

## [6.2.9](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.8...v6.2.9) (2026-10-20)


### Bug Fixes

* **api:** Clarify that excluded_contact_ids accepts at most 1,000 contact IDs. ([67e7ac5](https://github.com/RetellAI/retell-python-sdk/commit/67e7ac58388cbe884f3e97c42e61badbc07c1514))

## [6.2.8](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.7...v6.2.8) (2026-10-17)


### Bug Fixes

* **api:** Add SMS sender and destination options, plus `speak_after_execution`, to SMS tools and nodes. ([8d6d4ff](https://github.com/RetellAI/retell-python-sdk/commit/8d6d4ff219a02bb7bb516a0305f2a15ae93167f9))
* **api:** Clarify chart type behavior and revise the live-call takeover description for PCI sessions. ([8d6d4ff](https://github.com/RetellAI/retell-python-sdk/commit/8d6d4ff219a02bb7bb516a0305f2a15ae93167f9))
* **api:** Remove the deprecated `multi` scalar from agent language fields; use a locale or locale array instead. ([8d6d4ff](https://github.com/RetellAI/retell-python-sdk/commit/8d6d4ff219a02bb7bb516a0305f2a15ae93167f9))

## [6.2.7](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.6...v6.2.7) (2026-10-15)


### Bug Fixes

* **api:** Add a 409 Conflict response for takeOverLiveCall when a PCI session is active. ([c383015](https://github.com/RetellAI/retell-python-sdk/commit/c383015b5b211949fe6b77a9d880beb7342689b5))
* **api:** Add is_transfer_agent to agent create requests, agent responses, and agent list filters. ([c3eaf6d](https://github.com/RetellAI/retell-python-sdk/commit/c3eaf6d20dd3bc2972d08fc418043bc4ea642aed))
* **api:** Add model_ultrafast and ultrafast override fields to Retell LLM configurations. ([207e06f](https://github.com/RetellAI/retell-python-sdk/commit/207e06fb009116fcaacd4ce708d186271f01769e))
* **api:** api update ([87bdfdd](https://github.com/RetellAI/retell-python-sdk/commit/87bdfdd67eb16fad3988e5913cd263f40ec5483b))
* **api:** Clarify that AgentOverrideRequest uses the latest version when no response-engine version is provided. ([747ff86](https://github.com/RetellAI/retell-python-sdk/commit/747ff86e2ec32bdcd164cf1330adead3439226b8))

## [6.2.6](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.5...v6.2.6) (2026-10-13)


### Bug Fixes

* **api:** Add the new `type` field to tool call invocation messages and document known values. ([4ce4443](https://github.com/RetellAI/retell-python-sdk/commit/4ce4443a9b473b2d86d34f55d617225f533a5259))
* **api:** Clarify that `name` contains the configured tool or node name, not the tool kind. ([4ce4443](https://github.com/RetellAI/retell-python-sdk/commit/4ce4443a9b473b2d86d34f55d617225f533a5259))
* **api:** Remove gpt-4.1-nano and claude-4.5-sonnet from LLM model enums. ([7cdf93e](https://github.com/RetellAI/retell-python-sdk/commit/7cdf93e62c6c783370ba761fb436bb28049918a8))

## [6.2.5](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.4...v6.2.5) (2026-10-09)


### Bug Fixes

* **api:** Add name character and length requirements to AppTool and SendSMSTool tool names. ([54eb1fe](https://github.com/RetellAI/retell-python-sdk/commit/54eb1feba6c1892d9e7c2b929958f3d43c94ce71))


### Chores

* **sdks:** refresh generated assets ([35e68a3](https://github.com/RetellAI/retell-python-sdk/commit/35e68a3a55aaa4c1eee5be6bcb00f5a8d159e557))

## [6.2.4](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.3...v6.2.4) (2026-10-08)


### Bug Fixes

* **api:** sync OpenAPI from retell-backend ([97fd5f5](https://github.com/RetellAI/retell-python-sdk/commit/97fd5f58cf4f657e5ab18e69602c0b79f8516bf3))


### Chores

* preserve production workflow files ([8d1908c](https://github.com/RetellAI/retell-python-sdk/commit/8d1908cb5fe195a08eefa36d568e4b5ca7fd0b4e))

## [6.2.3](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.2...v6.2.3) (2026-10-08)


### Bug Fixes

* **api:** sync OpenAPI from retell-backend ([88b031a](https://github.com/RetellAI/retell-python-sdk/commit/88b031a72fb1ccf923203d5a9e7a486f50bf13ed))


### Chores

* preserve production workflow files ([52266a3](https://github.com/RetellAI/retell-python-sdk/commit/52266a3eda82ec7734137301b44b01118ae66239))

## [6.2.2](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.1...v6.2.2) (2026-10-08)


### Chores

* preserve production workflow files ([40532e0](https://github.com/RetellAI/retell-python-sdk/commit/40532e09cf12723db6f3803a22a8d4f6c290c3eb))

## [6.2.1](https://github.com/RetellAI/retell-python-sdk/compare/v6.2.0...v6.2.1) (2026-10-07)


### Chores

* preserve production workflow files ([365fbd2](https://github.com/RetellAI/retell-python-sdk/commit/365fbd2fb5610341dc1d35c2e9a9a3082cf903bc))
* **sdks:** refresh generated assets ([137f031](https://github.com/RetellAI/retell-python-sdk/commit/137f0317220d163256636de41cfd83568b579701))

## [6.2.0](https://github.com/RetellAI/retell-python-sdk/compare/v6.1.1...v6.2.0) (2026-10-07)


### Features

* **api:** sync OpenAPI from retell-backend ([745190f](https://github.com/RetellAI/retell-python-sdk/commit/745190fb960f07d4de144b819cd82de336488a01))


### Chores

* preserve production workflow files ([ceb0bc1](https://github.com/RetellAI/retell-python-sdk/commit/ceb0bc1a7623f7014fc557ff33f61a87db2459f3))

## [6.1.1](https://github.com/RetellAI/retell-python-sdk/compare/v6.1.0...v6.1.1) (2026-10-05)


### Bug Fixes

* **sdks:** re-anchor custom-code seals on staging main ([3e38345](https://github.com/RetellAI/retell-python-sdk/commit/3e3834561aa158d32dc62dae2b56376cf0d5cc37))


### Chores

* preserve production workflow files ([d85dc66](https://github.com/RetellAI/retell-python-sdk/commit/d85dc6654b07a82282fde10248caec09f792c78f))

## [6.1.0](https://github.com/RetellAI/retell-python-sdk/compare/v6.0.1...v6.1.0) (2026-10-05)


### Features

* **api:** sync OpenAPI from retell-backend ([a48276a](https://github.com/RetellAI/retell-python-sdk/commit/a48276acfbf6206245e5eba27cdc8cb6a7ac2a80))


### Chores

* preserve production workflow files ([07833c9](https://github.com/RetellAI/retell-python-sdk/commit/07833c923bd51315dadc70b35b80ae143d52e862))

## [6.0.1](https://github.com/RetellAI/retell-python-sdk/compare/v6.0.0...v6.0.1) (2026-09-14)


### Chores

* preserve production workflow files ([af09c02](https://github.com/RetellAI/retell-python-sdk/commit/af09c026fdbd75274bc1985839481b7f5fac6092))
* **sdks:** refresh generated assets ([fa5a373](https://github.com/RetellAI/retell-python-sdk/commit/fa5a37322af9fc8454f1818e296e8b1568c1b78f))

## [6.0.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.66.1...v6.0.0) (2026-09-14)


### ⚠ BREAKING CHANGES

* **api:** sync removed endpoints from retell-backend

### Features

* **api:** sync removed endpoints from retell-backend ([0153b25](https://github.com/RetellAI/retell-python-sdk/commit/0153b25666e5409410454d09653d33657ee8af72))


### Chores

* preserve production workflow files ([3a06229](https://github.com/RetellAI/retell-python-sdk/commit/3a062298434ef62fe88e3c672ab39f335046c40f))

## [5.66.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.66.0...v5.66.1) (2026-09-11)


### Bug Fixes

* **types:** update published source module resolution ([545daa6](https://github.com/RetellAI/retell-python-sdk/commit/545daa61e0cac21ee035dbb9b9291ccf30864a98))


### Chores

* preserve production workflow files ([e0191db](https://github.com/RetellAI/retell-python-sdk/commit/e0191dbcd54278cbb167170fd7846820b1c932e0))

## [5.66.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.65.0...v5.66.0) (2026-09-10)


### Features

* **api:** api update ([3471d56](https://github.com/RetellAI/retell-python-sdk/commit/3471d566283e1e3360e7e5c28ba6d3f8409779d2))


### Chores

* preserve production workflow files ([23f1b1b](https://github.com/RetellAI/retell-python-sdk/commit/23f1b1bd80245d4f6ab9295bd829ee3b8eb901f2))

## [5.65.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.64.0...v5.65.0) (2026-09-10)


### Features

* **api:** api update ([baa52dd](https://github.com/RetellAI/retell-python-sdk/commit/baa52ddc907eb44ec3e39c91bf56b34c6e90a9c9))
* **api:** api update ([fdcf3c4](https://github.com/RetellAI/retell-python-sdk/commit/fdcf3c404dad0bcdf1f68eecda754152d3ecebdd))
* **api:** api update ([3838870](https://github.com/RetellAI/retell-python-sdk/commit/3838870a600fa938d540adccc456d327f0f1c296))
* **api:** api update ([e491ec5](https://github.com/RetellAI/retell-python-sdk/commit/e491ec52a39740657baa39c7dc112c8b4128a149))
* **api:** api update ([97f1623](https://github.com/RetellAI/retell-python-sdk/commit/97f1623a7ecd99b571254a7c361d626dcc970b79))
* **api:** api update ([16c2274](https://github.com/RetellAI/retell-python-sdk/commit/16c2274134de2f380798476473f037f0bf10275a))
* **api:** api update ([8d9ee8a](https://github.com/RetellAI/retell-python-sdk/commit/8d9ee8a5ebbedb59ace1ccc9215fb15d25265c56))
* **api:** release accumulated SDK updates ([#502](https://github.com/RetellAI/retell-python-sdk/issues/502)) ([3877699](https://github.com/RetellAI/retell-python-sdk/commit/38776994e40b240316b99841c03ac669a3c585f9))


### Bug Fixes

* **ci:** restore SDK releases with the existing GitHub App ([#503](https://github.com/RetellAI/retell-python-sdk/issues/503)) ([9cbfca1](https://github.com/RetellAI/retell-python-sdk/commit/9cbfca10cfc1146c2f1eac265c0303d170168f05))


### Chores

* preserve production workflow files ([16a64fb](https://github.com/RetellAI/retell-python-sdk/commit/16a64fbb69a1aa45dabc9a8f3c186d9baf909c24))


### Documentation

* overhaul guide for browser web calls; simplify setup and clarify transcript/audio features ([eb3f0d3](https://github.com/RetellAI/retell-python-sdk/commit/eb3f0d3241547a0b0f127b922afb3609d96b7154))
* remove `create-web-v3` endpoint from config and map exclusion reasoning ([003036c](https://github.com/RetellAI/retell-python-sdk/commit/003036ccb077a7440b0542a01bcd55e64df625da))

## [5.64.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.61.0...v5.64.0) (2026-08-23)


### Features

* **api:** api update ([a7267c3](https://github.com/RetellAI/retell-python-sdk/commit/a7267c36bc6775d469cb3cffd8cd23c75b6a871f))
* **api:** expose contact, app, and CRM APIs in API reference and SDKs ([a2ade63](https://github.com/RetellAI/retell-python-sdk/commit/a2ade63b58a71fbd0da7e8c542e4ebc73bd29271))


### Chores

* preserve production workflow files ([ebd7949](https://github.com/RetellAI/retell-python-sdk/commit/ebd794948a9cb7165329da6c458a8883dd25c597))

## [5.61.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.60.0...v5.61.0) (2026-08-10)


### Features

* **api:** api update ([4d9257e](https://github.com/RetellAI/retell-python-sdk/commit/4d9257ef02bdc29d5eb44d439988e73f60089148))


### Chores

* preserve production workflow files ([edc85e4](https://github.com/RetellAI/retell-python-sdk/commit/edc85e4dd308870de5b06171bd4abe99e725c553))

## [5.60.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.59.0...v5.60.0) (2026-08-01)


### Features

* **api:** api update ([e66311e](https://github.com/RetellAI/retell-python-sdk/commit/e66311ebe5bb4bc4cc341300afda4ce81153b94b))


### Chores

* preserve production workflow files ([b6a1838](https://github.com/RetellAI/retell-python-sdk/commit/b6a1838e73af9e12acc8b90fc88be38e272f2bf4))

## [5.59.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.58.0...v5.59.0) (2026-07-31)


### Features

* **api:** api update ([8db3f55](https://github.com/RetellAI/retell-python-sdk/commit/8db3f557ba549de9a3c3adb8816ed982761647b1))


### Chores

* preserve production workflow files ([6064a87](https://github.com/RetellAI/retell-python-sdk/commit/6064a8718916e364934d1d033dc8b9c522612340))

## [5.58.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.57.2...v5.58.0) (2026-07-30)


### Features

* **sdks:** expose live updates and analysis reruns ([54996b1](https://github.com/RetellAI/retell-python-sdk/commit/54996b124d05717af5f4d6709994d69d18d9cec6))


### Chores

* preserve production workflow files ([924da2f](https://github.com/RetellAI/retell-python-sdk/commit/924da2f987e2dc50bef0226e32047ef9627eec81))

## [5.57.2](https://github.com/RetellAI/retell-python-sdk/compare/v5.57.1...v5.57.2) (2026-07-30)


### Bug Fixes

* **webhooks:** harden signature verification ([#4](https://github.com/RetellAI/retell-python-sdk/issues/4)) ([6ec8602](https://github.com/RetellAI/retell-python-sdk/commit/6ec8602981e477cf9c4003384c5d9fc9cfb5aa57))


### Chores

* preserve production workflow files ([2e1ab60](https://github.com/RetellAI/retell-python-sdk/commit/2e1ab60af9a9662454271b3cdf91bec1d387335f))

## [5.57.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.57.0...v5.57.1) (2026-07-30)


### Bug Fixes

* **multipart:** use bare file array field names ([481281a](https://github.com/RetellAI/retell-python-sdk/commit/481281a29cfcdacc4935e0b813eb3a75f0def28c))
* **multipart:** use bare file array field names ([377f072](https://github.com/RetellAI/retell-python-sdk/commit/377f0720ac978819f24e5ec0bf7f89ee34ec1844))


### Chores

* preserve production workflow files ([b255e7e](https://github.com/RetellAI/retell-python-sdk/commit/b255e7e5b3ad0cb95ad37150b0597b97a93c910f))

## [5.57.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.56.1...v5.57.0) (2026-07-28)


### Features

* **api:** api update ([626c03b](https://github.com/RetellAI/retell-python-sdk/commit/626c03be40dbde240f21bbc85512a9a289b13b2d))


### Chores

* preserve production workflow files ([c7945c6](https://github.com/RetellAI/retell-python-sdk/commit/c7945c6b8e6dd1f0cdc44ca7370f2e59dab695e6))

## [5.56.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.56.0...v5.56.1) (2026-07-23)


### Chores

* preserve production workflow files ([a16215b](https://github.com/RetellAI/retell-python-sdk/commit/a16215b2ebc789fcb2510b128c53277e198a425b))

## [5.56.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.55.0...v5.56.0) (2026-07-22)


### Features

* **api:** api update ([f73d299](https://github.com/RetellAI/retell-python-sdk/commit/f73d2993321831cc7d41d6b0e2bf0ec338cdd743))


### Chores

* preserve production workflow files ([325aa95](https://github.com/RetellAI/retell-python-sdk/commit/325aa95896b6c5621340dba412806752fadca5d7))

## [5.55.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.54.0...v5.55.0) (2026-07-09)


### Features

* **api:** api update ([831f27d](https://github.com/RetellAI/retell-python-sdk/commit/831f27d873ce6eff926d370d751fdc4c1584d45f))


### Chores

* preserve production workflow files ([d2ceaf3](https://github.com/RetellAI/retell-python-sdk/commit/d2ceaf3bcadb016214205446c365ee565aac49f9))

## [5.54.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.53.0...v5.54.0) (2026-07-08)


### Features

* **api:** api update ([e7e729f](https://github.com/RetellAI/retell-python-sdk/commit/e7e729fc17e4d264a22142eaf26d405cfd6593aa))
* **api:** api update ([dfce78e](https://github.com/RetellAI/retell-python-sdk/commit/dfce78e5398a5c0ec272b3852598770b40c7204c))
* **api:** api update ([4dc0a99](https://github.com/RetellAI/retell-python-sdk/commit/4dc0a990089765f8fc19c67bf886a64451fd9fc0))
* **api:** api update ([a05cffa](https://github.com/RetellAI/retell-python-sdk/commit/a05cffacd3f4159c0cdeb8b02d8ee81b010a7fda))
* **api:** api update ([9e80f55](https://github.com/RetellAI/retell-python-sdk/commit/9e80f556b2de52668b20bf9d30ced35ea4c9e337))


### Chores

* preserve production workflow files ([8683b11](https://github.com/RetellAI/retell-python-sdk/commit/8683b11151829ffa2179b286610cfaa4f488f854))

## [5.53.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.52.0...v5.53.0) (2026-06-24)


### Features

* **api:** api update ([36d42b3](https://github.com/RetellAI/retell-python-sdk/commit/36d42b3c8e89fe81b753bdfc3a31971febd3e1f4))


### Chores

* preserve production workflow files ([45d7aed](https://github.com/RetellAI/retell-python-sdk/commit/45d7aed33c6aaea6b9bdf9c152cfbb9270f7097d))

## [5.52.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.51.0...v5.52.0) (2026-06-23)


### Features

* **api:** api update ([8ce76d0](https://github.com/RetellAI/retell-python-sdk/commit/8ce76d0de39343ae3e83217f1a8f34dbff60b440))


### Chores

* preserve production workflow files ([5540212](https://github.com/RetellAI/retell-python-sdk/commit/5540212198562befd780b811a3aa9cb1d22ea0a0))

## [5.51.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.50.0...v5.51.0) (2026-06-17)


### Features

* **api:** api update ([73dec56](https://github.com/RetellAI/retell-python-sdk/commit/73dec56f49821452f30a7cd89c303f5505c16c4a))


### Chores

* preserve production workflow files ([09d57b1](https://github.com/RetellAI/retell-python-sdk/commit/09d57b17aa3af1462458321627f90c5c16410e4c))

## [5.50.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.49.0...v5.50.0) (2026-06-16)


### Features

* **api:** api update ([91b673c](https://github.com/RetellAI/retell-python-sdk/commit/91b673c334463c107e36f7a1a5d8cde306a9f82a))


### Chores

* preserve production workflow files ([94c2f0d](https://github.com/RetellAI/retell-python-sdk/commit/94c2f0d4eb4c8e820676984beb3ac509c3bd60d6))

## [5.49.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.48.0...v5.49.0) (2026-06-08)


### Features

* **api:** api update ([0e6c50c](https://github.com/RetellAI/retell-python-sdk/commit/0e6c50c808e8b1d96d95462fac7d9538d22b7bd1))


### Chores

* preserve production workflow files ([c30cbb5](https://github.com/RetellAI/retell-python-sdk/commit/c30cbb563f3394750695a99381d2fb40cebb19b0))

## [5.48.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.47.0...v5.48.0) (2026-06-04)


### Features

* **api:** api update ([0922f59](https://github.com/RetellAI/retell-python-sdk/commit/0922f592d548608dee1f563f927cdcf47b7df267))


### Chores

* preserve production workflow files ([3453b45](https://github.com/RetellAI/retell-python-sdk/commit/3453b45bf8185d3c293702310357dd38260dff11))

## [5.47.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.46.0...v5.47.0) (2026-06-04)


### Features

* **api:** api update ([346634f](https://github.com/RetellAI/retell-python-sdk/commit/346634f3547846366a241260f4585f776bad8cc5))


### Chores

* preserve production workflow files ([2e271d2](https://github.com/RetellAI/retell-python-sdk/commit/2e271d2bb76823939dc1dcff62a9fa484204bf1a))

## [5.46.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.45.3...v5.46.0) (2026-06-03)


### Features

* **api:** api update ([e8599c9](https://github.com/RetellAI/retell-python-sdk/commit/e8599c933355aef8b1ec14e264cc151be3d742fe))


### Chores

* preserve production workflow files ([02fb027](https://github.com/RetellAI/retell-python-sdk/commit/02fb027422e35b17bc2b849b4f071891ed568240))

## [5.45.3](https://github.com/RetellAI/retell-python-sdk/compare/v5.45.2...v5.45.3) (2026-06-01)


### Chores

* preserve production workflow files ([796a30b](https://github.com/RetellAI/retell-python-sdk/commit/796a30b644e349ffd5ca2115e150905c9b16ae06))

## [5.45.2](https://github.com/RetellAI/retell-python-sdk/compare/v5.45.1...v5.45.2) (2026-06-01)


### Chores

* preserve production workflow files ([2873729](https://github.com/RetellAI/retell-python-sdk/commit/28737294ed63d5f974ff3dc930db9a7fb2ec50b3))


### Documentation

* fix OpenAPI phone number description typo ([967f88b](https://github.com/RetellAI/retell-python-sdk/commit/967f88bbb7fd117fc24a8cd9c7c8416eaa6ba51a))

## [5.45.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.45.0...v5.45.1) (2026-05-30)


### Bug Fixes

* **api:** clarify inbound webhook description ([9638b62](https://github.com/RetellAI/retell-python-sdk/commit/9638b626e6f5d406423c888bb0395c45327673fb))


### Chores

* preserve production workflow files ([4bed949](https://github.com/RetellAI/retell-python-sdk/commit/4bed9492d6abaa99b1bb5c45d8ebb2d46cecc8b4))

## [5.45.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.44.1...v5.45.0) (2026-05-29)


### Features

* **api:** api update ([2f12990](https://github.com/RetellAI/retell-python-sdk/commit/2f12990411eddc2e1d584266b5787e9a38f54ae1))


### Chores

* preserve production workflow files ([8e839ba](https://github.com/RetellAI/retell-python-sdk/commit/8e839bae64ec3a2b4e61a196ca772c6695014dfc))

## [5.44.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.44.0...v5.44.1) (2026-05-29)


### Chores

* restore stlc auto-merge triggers ([5f38f95](https://github.com/RetellAI/retell-python-sdk/commit/5f38f95c5a65f79aedc16da6277c8800f4d05ffc))

## 5.44.0 (2026-05-29)

Full Changelog: [v5.43.1...v5.44.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.43.1...v5.44.0)

### Features

* **api:** api update ([a559d90](https://github.com/RetellAI/retell-python-sdk/commit/a559d9031cc2e111ae02a19ce988b8042c137526))


### Chores

* disable stlc auto-merge workflow ([83fc966](https://github.com/RetellAI/retell-python-sdk/commit/83fc96699b82d56652355396723f52caeb837842))

## 5.43.1 (2026-05-29)

Full Changelog: [v5.43.0...v5.43.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.43.0...v5.43.1)

### Chores

* add release-please workflow ([2ded49b](https://github.com/RetellAI/retell-python-sdk/commit/2ded49be02e1471bef0968f422c1cbf19314119b))
* add SDK auto-merge workflow ([0966b89](https://github.com/RetellAI/retell-python-sdk/commit/0966b89b08dcb1ab507511b480270961bf8332b0))
* harden SDK auto-merge workflow ([be57a3f](https://github.com/RetellAI/retell-python-sdk/commit/be57a3f70524d1f4bad69b37b73b383efb4c48d6))
* restrict SDK auto-merge to same-repo branches ([4644075](https://github.com/RetellAI/retell-python-sdk/commit/4644075b17cc17443e67bc8fafa3ffe8e0e65e85))

## 5.43.0 (2026-05-28)

Full Changelog: [v5.42.0...v5.43.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.42.0...v5.43.0)

### Features

* **api:** api update ([29e1c4d](https://github.com/RetellAI/retell-python-sdk/commit/29e1c4d6e25d0a822300c080226d435b36dce9df))

## 5.42.0 (2026-05-28)

Full Changelog: [v5.41.0...v5.42.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.41.0...v5.42.0)

### Features

* **api:** api update ([613e4a7](https://github.com/RetellAI/retell-python-sdk/commit/613e4a75204e6858e2e609c1b41bac17c512f746))

## 5.41.0 (2026-05-21)

Full Changelog: [v5.40.0...v5.41.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.40.0...v5.41.0)

### Features

* **api:** api update ([bac6318](https://github.com/RetellAI/retell-python-sdk/commit/bac63189e8fc23dc646e5922fe239849eb1dd57f))

## 5.40.0 (2026-05-18)

Full Changelog: [v5.39.1...v5.40.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.39.1...v5.40.0)

### Features

* **api:** api update ([ceb0464](https://github.com/RetellAI/retell-python-sdk/commit/ceb0464f9818fc980045324aad0dbccbefbe02c1))

## 5.39.1 (2026-05-13)

Full Changelog: [v5.39.0...v5.39.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.39.0...v5.39.1)

## 5.39.0 (2026-05-12)

Full Changelog: [v5.38.0...v5.39.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.38.0...v5.39.0)

### Features

* **api:** api update ([21d6b47](https://github.com/RetellAI/retell-python-sdk/commit/21d6b47b63e65ef476a2f4d32e71f2a23c81b77e))

## 5.38.0 (2026-05-12)

Full Changelog: [v5.37.0...v5.38.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.37.0...v5.38.0)

### Features

* **internal/types:** support eagerly validating pydantic iterators ([593e797](https://github.com/RetellAI/retell-python-sdk/commit/593e7977a7681f20fcc0cc18f550643b71fef380))

## 5.37.0 (2026-05-11)

Full Changelog: [v5.36.0...v5.37.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.36.0...v5.37.0)

### Features

* **api:** api update ([5af4d59](https://github.com/RetellAI/retell-python-sdk/commit/5af4d59e59374bf64b3ed6fbd6d99d3e9209136a))

## 5.36.0 (2026-05-11)

Full Changelog: [v5.35.1...v5.36.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.35.1...v5.36.0)

### Features

* **api:** api update ([73255b6](https://github.com/RetellAI/retell-python-sdk/commit/73255b60b44c83c08c88cc59395c5ca01211f4cb))

## 5.35.1 (2026-05-09)

Full Changelog: [v5.35.0...v5.35.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.35.0...v5.35.1)

### Bug Fixes

* **client:** add missing f-string prefix in file type error message ([291d6f4](https://github.com/RetellAI/retell-python-sdk/commit/291d6f41f0ebe9b8de3fb0e148218495098c959b))

## 5.35.0 (2026-05-08)

Full Changelog: [v5.34.0...v5.35.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.34.0...v5.35.0)

### Features

* **api:** api update ([d6f6e03](https://github.com/RetellAI/retell-python-sdk/commit/d6f6e03394a0f9c57fbf3fc73c7dcbc365a499a3))

## 5.34.0 (2026-05-08)

Full Changelog: [v5.33.0...v5.34.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.33.0...v5.34.0)

### Features

* **api:** api update ([9115987](https://github.com/RetellAI/retell-python-sdk/commit/9115987a6f008ebd1a8440eb146a6ccb5b9f7657))

## 5.33.0 (2026-05-08)

Full Changelog: [v5.32.0...v5.33.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.32.0...v5.33.0)

### Features

* **api:** api update ([623027b](https://github.com/RetellAI/retell-python-sdk/commit/623027bb5156d72349782b28a012f1c36dc43f58))

## 5.32.0 (2026-05-07)

Full Changelog: [v5.31.0...v5.32.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.31.0...v5.32.0)

### Features

* **api:** api update ([2f27f86](https://github.com/RetellAI/retell-python-sdk/commit/2f27f860d6f14e4c3ac97440ce33ff80990b3624))

## 5.31.0 (2026-05-05)

Full Changelog: [v5.30.0...v5.31.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.30.0...v5.31.0)

### Features

* **api:** api update ([3e27125](https://github.com/RetellAI/retell-python-sdk/commit/3e27125f49792d65e27cfa26ed8b319e85775e2b))
* **api:** api update ([b0ca46f](https://github.com/RetellAI/retell-python-sdk/commit/b0ca46f13bc0929480684322fa3b3018f52e3b96))
* support setting headers via env ([ad2a728](https://github.com/RetellAI/retell-python-sdk/commit/ad2a728de37bc36ab124e82130b28e0a87c99df1))


### Bug Fixes

* use correct field name format for multipart file arrays ([b7a5c04](https://github.com/RetellAI/retell-python-sdk/commit/b7a5c04d8509ecea70e354ac91b4062e48e7743c))


### Chores

* **internal:** reformat pyproject.toml ([19515b0](https://github.com/RetellAI/retell-python-sdk/commit/19515b0a2213b4907e6422047b758731f68d5e1b))

## 5.30.0 (2026-04-27)

Full Changelog: [v5.29.0...v5.30.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.29.0...v5.30.0)

### Features

* **api:** api update ([b592d6b](https://github.com/RetellAI/retell-python-sdk/commit/b592d6b7da99e4f8fa34b1360ea1d83115905374))

## 5.29.0 (2026-04-27)

Full Changelog: [v5.28.0...v5.29.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.28.0...v5.29.0)

### Features

* **api:** api update ([cd25a42](https://github.com/RetellAI/retell-python-sdk/commit/cd25a42a765006cec01dc1758746be5c13fe78cd))

## 5.28.0 (2026-04-23)

Full Changelog: [v5.27.1...v5.28.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.27.1...v5.28.0)

### Features

* **api:** api update ([e064a51](https://github.com/RetellAI/retell-python-sdk/commit/e064a51c1b002b945a1788f3f5440c60168acf09))

## 5.27.1 (2026-04-23)

Full Changelog: [v5.27.0...v5.27.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.27.0...v5.27.1)

### Chores

* **internal:** more robust bootstrap script ([0823005](https://github.com/RetellAI/retell-python-sdk/commit/08230055b4d763e96698f67bccde9a9bcc66c3b7))

## 5.27.0 (2026-04-23)

Full Changelog: [v5.26.0...v5.27.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.26.0...v5.27.0)

### Features

* **api:** api update ([17ecb2c](https://github.com/RetellAI/retell-python-sdk/commit/17ecb2c2f0c0dce30ca1de2c771b0c09b48f3435))

## 5.26.0 (2026-04-21)

Full Changelog: [v5.25.1...v5.26.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.25.1...v5.26.0)

### Features

* **api:** api update ([cf35bc0](https://github.com/RetellAI/retell-python-sdk/commit/cf35bc0e0bc91087ff291519368c31d79f5eb965))
* **api:** api update ([f713a5c](https://github.com/RetellAI/retell-python-sdk/commit/f713a5caca59576e67eacdc0e1ef7d187ad55848))


### Bug Fixes

* ensure file data are only sent as 1 parameter ([f78c675](https://github.com/RetellAI/retell-python-sdk/commit/f78c6756701a322eaffc2fd88926dc23be926b69))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([b0c4a11](https://github.com/RetellAI/retell-python-sdk/commit/b0c4a11c769cc0483e7cfff7646feb11f17ef7e5))

## 5.25.1 (2026-04-08)

Full Changelog: [v5.25.0...v5.25.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.25.0...v5.25.1)

### Bug Fixes

* **client:** preserve hardcoded query params when merging with user params ([30b8c01](https://github.com/RetellAI/retell-python-sdk/commit/30b8c013334553f994379d10f762de3826edcbce))

## 5.25.0 (2026-04-02)

Full Changelog: [v5.24.0...v5.25.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.24.0...v5.25.0)

### Features

* **api:** api update ([2718f4b](https://github.com/RetellAI/retell-python-sdk/commit/2718f4b8f33771777048d98734b577430dc0abad))

## 5.24.0 (2026-04-01)

Full Changelog: [v5.23.0...v5.24.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.23.0...v5.24.0)

### Features

* **api:** api update ([bef8663](https://github.com/RetellAI/retell-python-sdk/commit/bef8663280eb89c6bf06f990a37059ebcb0f80ca))

## 5.23.0 (2026-03-27)

Full Changelog: [v5.22.2...v5.23.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.22.2...v5.23.0)

### Features

* **internal:** implement indices array format for query and form serialization ([47b841a](https://github.com/RetellAI/retell-python-sdk/commit/47b841a1bf585620190b69e685d5f6e01a36cd55))


### Chores

* **ci:** skip lint on metadata-only changes ([73e065b](https://github.com/RetellAI/retell-python-sdk/commit/73e065b3bc7d6cd7a85356dd4856efd3883d0a84))

## 5.22.2 (2026-03-24)

Full Changelog: [v5.22.1...v5.22.2](https://github.com/RetellAI/retell-python-sdk/compare/v5.22.1...v5.22.2)

### Chores

* **internal:** update gitignore ([1560259](https://github.com/RetellAI/retell-python-sdk/commit/15602593b2278264cabe693f79e23cd7e3892edc))

## 5.22.1 (2026-03-20)

Full Changelog: [v5.22.0...v5.22.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.22.0...v5.22.1)

### Bug Fixes

* sanitize endpoint path params ([4bf2810](https://github.com/RetellAI/retell-python-sdk/commit/4bf2810aa3bb318f4920c3f8a5fdc881ef2c0475))

## 5.22.0 (2026-03-19)

Full Changelog: [v5.21.0...v5.22.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.21.0...v5.22.0)

### Features

* **api:** api update ([a002ca2](https://github.com/RetellAI/retell-python-sdk/commit/a002ca283f0c987c05b307bf5516ea6273d0c0c4))

## 5.21.0 (2026-03-17)

Full Changelog: [v5.20.3...v5.21.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.20.3...v5.21.0)

### Features

* **api:** api update ([e4d03b9](https://github.com/RetellAI/retell-python-sdk/commit/e4d03b9913ea830830ea9c56e888d4b080d04dcc))


### Chores

* **internal:** tweak CI branches ([73cfd6d](https://github.com/RetellAI/retell-python-sdk/commit/73cfd6d6382df395e038b2d3d7cedc48645f74fb))

## 5.20.3 (2026-03-17)

Full Changelog: [v5.20.2...v5.20.3](https://github.com/RetellAI/retell-python-sdk/compare/v5.20.2...v5.20.3)

### Bug Fixes

* **deps:** bump minimum typing-extensions version ([d96e45b](https://github.com/RetellAI/retell-python-sdk/commit/d96e45bb1b1fc7a7bd17ca522afd33bb3cdf19bc))

## 5.20.2 (2026-03-17)

Full Changelog: [v5.20.1...v5.20.2](https://github.com/RetellAI/retell-python-sdk/compare/v5.20.1...v5.20.2)

### Bug Fixes

* **pydantic:** do not pass `by_alias` unless set ([9066854](https://github.com/RetellAI/retell-python-sdk/commit/90668542c5bc6ad80a47db8074d78251f5e8ab8d))

## 5.20.1 (2026-03-13)

Full Changelog: [v5.20.0...v5.20.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.20.0...v5.20.1)

### Chores

* **internal:** codegen related update ([af91596](https://github.com/RetellAI/retell-python-sdk/commit/af9159603b24ec07ed12cf9113f3b411d053614c))

## 5.20.0 (2026-03-09)

Full Changelog: [v5.19.0...v5.20.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.19.0...v5.20.0)

### Features

* **api:** api update ([fd891c7](https://github.com/RetellAI/retell-python-sdk/commit/fd891c792ac00c14c12cd6c53c6194cba18502a0))


### Bug Fixes

* **multipart:** correct file array field names and clean up empty arrays ([3059fa3](https://github.com/RetellAI/retell-python-sdk/commit/3059fa3b997fd4b9e542f531355ed1949365b582))


### Chores

* **ci:** skip uploading artifacts on stainless-internal branches ([f8d6bc5](https://github.com/RetellAI/retell-python-sdk/commit/f8d6bc5a03c1c76dfc86f207deaef831ef83096b))
* update placeholder string ([078306b](https://github.com/RetellAI/retell-python-sdk/commit/078306bb3f657022bc6dc28e465e807f8164988d))

## 5.19.0 (2026-03-06)

Full Changelog: [v5.18.0...v5.19.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.18.0...v5.19.0)

### Features

* **api:** api update ([048c994](https://github.com/RetellAI/retell-python-sdk/commit/048c994eb0b7f93e25fe2fe7634d57b91be1998f))

## 5.18.0 (2026-03-04)

Full Changelog: [v5.17.1...v5.18.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.17.1...v5.18.0)

### Features

* **api:** api update ([99e1d0d](https://github.com/RetellAI/retell-python-sdk/commit/99e1d0d62f8d3997add5f38132d7fd77edfcddcd))

## 5.17.1 (2026-03-04)

Full Changelog: [v5.17.0...v5.17.1](https://github.com/RetellAI/retell-python-sdk/compare/v5.17.0...v5.17.1)

### Chores

* configure new SDK language ([2ee729d](https://github.com/RetellAI/retell-python-sdk/commit/2ee729d142325660d4d2e3e98fa6b08f328ccfd6))

## 5.17.0 (2026-02-26)

Full Changelog: [v5.16.0...v5.17.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.16.0...v5.17.0)

### Features

* **api:** api update ([e7a0bc2](https://github.com/RetellAI/retell-python-sdk/commit/e7a0bc219c32081e41b22b111c24f3ce0a504b99))


### Chores

* **internal:** make `test_proxy_environment_variables` more resilient to env ([f83ecdb](https://github.com/RetellAI/retell-python-sdk/commit/f83ecdb08b50480772ad6620a675719760c2675e))

## 5.16.0 (2026-02-24)

Full Changelog: [v5.15.0...v5.16.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.15.0...v5.16.0)

### Features

* **api:** api update ([5c04d9c](https://github.com/RetellAI/retell-python-sdk/commit/5c04d9cc0390ac5c4b60da3fe2b0f8e0f4ba0079))


### Chores

* **internal:** add request options to SSE classes ([97eb3a7](https://github.com/RetellAI/retell-python-sdk/commit/97eb3a77c73e89326c58c32db29bff2b34cdede3))
* **internal:** make `test_proxy_environment_variables` more resilient ([9f2422d](https://github.com/RetellAI/retell-python-sdk/commit/9f2422dd08f4d86c396449c250eccb4f5f1fb2dd))

## 5.15.0 (2026-02-23)

Full Changelog: [v5.14.0...v5.15.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.14.0...v5.15.0)

### Features

* **api:** api update ([78785a0](https://github.com/RetellAI/retell-python-sdk/commit/78785a04a58dcb8f7e44985e62ec3b054c328cf1))


### Chores

* **internal:** remove mock server code ([c8b915f](https://github.com/RetellAI/retell-python-sdk/commit/c8b915fa1325b03023346830d1f4be67662a3594))
* update mock server docs ([9d02f55](https://github.com/RetellAI/retell-python-sdk/commit/9d02f551c1acb858af2ece72c18bdb0311736b91))

## 5.14.0 (2026-02-18)

Full Changelog: [v5.13.0...v5.14.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.13.0...v5.14.0)

### Features

* **api:** api update ([8465d18](https://github.com/RetellAI/retell-python-sdk/commit/8465d1860c066f206391fdb104b63f801b3e0836))

## 5.13.0 (2026-02-13)

Full Changelog: [v5.12.0...v5.13.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.12.0...v5.13.0)

### Features

* **api:** api update ([56113ac](https://github.com/RetellAI/retell-python-sdk/commit/56113ac95d4fdcaa1e175c9cdf3da86c0b79794c))
* **api:** api update ([d8a6608](https://github.com/RetellAI/retell-python-sdk/commit/d8a660807df687086f5f3e5800216b4ffe6c65d8))


### Chores

* format all `api.md` files ([5b9eb97](https://github.com/RetellAI/retell-python-sdk/commit/5b9eb974f7a011d91d5ee321fb6e50b2eb4fdca5))
* **internal:** bump dependencies ([c64e69e](https://github.com/RetellAI/retell-python-sdk/commit/c64e69e869bc7f5d804cc4497488aedef1c92f8d))
* **internal:** fix lint error on Python 3.14 ([b39f745](https://github.com/RetellAI/retell-python-sdk/commit/b39f745b44c8ff39511ebf924c2e8f13d9460be2))

## 5.12.0 (2026-02-06)

Full Changelog: [v5.11.0...v5.12.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.11.0...v5.12.0)

### Features

* **api:** api update ([2d7e23c](https://github.com/RetellAI/retell-python-sdk/commit/2d7e23c33de6f991a240c92da3f8b0adfb4e97ba))
* **client:** add custom JSON encoder for extended type support ([c5a154a](https://github.com/RetellAI/retell-python-sdk/commit/c5a154ab7ac549e06a52bbb38b75b61e3aa77215))


### Chores

* **docs:** remove www prefix ([0d73db3](https://github.com/RetellAI/retell-python-sdk/commit/0d73db3ec947a867c7dcc9b92111fd3e5bb5e5dd))

## 5.11.0 (2026-01-30)

Full Changelog: [v5.10.0...v5.11.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.10.0...v5.11.0)

### Features

* **api:** api update ([1561c6f](https://github.com/RetellAI/retell-python-sdk/commit/1561c6fda52082ac5fce51ae4f94b2ad5de4e53b))


### Bug Fixes

* move verify back into init ([bed6088](https://github.com/RetellAI/retell-python-sdk/commit/bed60887fe24dd4f62151d53cc515ce17cc9ea0f))


### Chores

* **ci:** upgrade `actions/github-script` ([46aaa5d](https://github.com/RetellAI/retell-python-sdk/commit/46aaa5de15bf0b42c48ceecf133c40c08a17acd9))

## 5.10.0 (2026-01-19)

Full Changelog: [v5.9.0...v5.10.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.9.0...v5.10.0)

### Features

* **api:** api update ([5fb1ee5](https://github.com/RetellAI/retell-python-sdk/commit/5fb1ee5d2399c6aa2c5f7ae7be5d9112442777fb))
* **api:** api update ([c330aab](https://github.com/RetellAI/retell-python-sdk/commit/c330aabd867fd37b4191b30f141eb018964eed94))


### Chores

* **internal:** update `actions/checkout` version ([90aae9c](https://github.com/RetellAI/retell-python-sdk/commit/90aae9c66c2a5203da40df71fb41edcbc66b1670))

## 5.9.0 (2026-01-15)

Full Changelog: [v5.8.0...v5.9.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.8.0...v5.9.0)

### Features

* **api:** api update ([c61099d](https://github.com/RetellAI/retell-python-sdk/commit/c61099dd740a54e03363304ebd13a17069c28466))
* **client:** add support for binary request streaming ([09485ad](https://github.com/RetellAI/retell-python-sdk/commit/09485adc30476d0f7ae8677356cf72ad1393af8f))

## 5.8.0 (2026-01-07)

Full Changelog: [v5.7.0...v5.8.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.7.0...v5.8.0)

### Features

* **api:** api update ([4237d2d](https://github.com/RetellAI/retell-python-sdk/commit/4237d2d37f0540a6ca4d266ca3097d26db87f4a9))

## 5.7.0 (2026-01-02)

Full Changelog: [v5.6.0...v5.7.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.6.0...v5.7.0)

### Features

* **api:** api update ([50f1d71](https://github.com/RetellAI/retell-python-sdk/commit/50f1d711fe0dab8582edd4e993982ffb90dc212e))

## 5.6.0 (2025-12-26)

Full Changelog: [v5.5.0...v5.6.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.5.0...v5.6.0)

### Features

* **api:** api update ([d4bb0bf](https://github.com/RetellAI/retell-python-sdk/commit/d4bb0bf917214b62b35dda7d9b9117e8ff9a4947))

## 5.5.0 (2025-12-26)

Full Changelog: [v5.4.0...v5.5.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.4.0...v5.5.0)

### Features

* **api:** api update ([c186314](https://github.com/RetellAI/retell-python-sdk/commit/c1863149cacd68e033285ddb12864a8cf535b06f))
* **api:** api update ([67d4ab4](https://github.com/RetellAI/retell-python-sdk/commit/67d4ab4925b0e7c3ec27925ee50a63677b80d257))
* **api:** api update ([40a249a](https://github.com/RetellAI/retell-python-sdk/commit/40a249a576e97aba8b7766c1e9a3b87587d4f251))
* **api:** api update ([80f71ce](https://github.com/RetellAI/retell-python-sdk/commit/80f71ce2590bc0a8c932f372f7b5550573a3672e))

## 5.4.0 (2025-12-24)

Full Changelog: [v5.3.0...v5.4.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.3.0...v5.4.0)

### Features

* **api:** api update ([2349a95](https://github.com/RetellAI/retell-python-sdk/commit/2349a951f16fad0863621012d264487ad247bfb5))
* **api:** api update ([572f310](https://github.com/RetellAI/retell-python-sdk/commit/572f31000ac585e64af52f23c3799463e70559c8))
* **api:** api update ([7b3351c](https://github.com/RetellAI/retell-python-sdk/commit/7b3351c253578fac17777f0b0b301e473f188685))


### Bug Fixes

* use async_to_httpx_files in patch method ([6a0645f](https://github.com/RetellAI/retell-python-sdk/commit/6a0645fe7b74dffd8900cbb314e663aadf1f8248))


### Chores

* **internal:** add `--fix` argument to lint script ([82d5236](https://github.com/RetellAI/retell-python-sdk/commit/82d52361f1cfe228720f3129e8cf66a26feb91ec))
* speedup initial import ([d030f0c](https://github.com/RetellAI/retell-python-sdk/commit/d030f0c4a48f5e7e8547c9530f445742bacd0358))

## 5.3.0 (2025-12-17)

Full Changelog: [v5.2.0...v5.3.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.2.0...v5.3.0)

### Features

* **api:** api update ([d8d306c](https://github.com/RetellAI/retell-python-sdk/commit/d8d306cfafad3209bf46940abac06fd196dc7a9c))
* **api:** api update ([4a5f7fc](https://github.com/RetellAI/retell-python-sdk/commit/4a5f7fc6687ced775d3d5f2ff74c671746f09165))


### Chores

* **internal:** add missing files argument to base client ([29cd4f9](https://github.com/RetellAI/retell-python-sdk/commit/29cd4f9a77c30ff91c1959e14201932b14237071))

## 5.2.0 (2025-12-14)

Full Changelog: [v5.1.0...v5.2.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.1.0...v5.2.0)

### Features

* **api:** api update ([023b418](https://github.com/RetellAI/retell-python-sdk/commit/023b418fbb94e56f0ce2f710f3c5712246ca8a87))


### Bug Fixes

* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([a52aadc](https://github.com/RetellAI/retell-python-sdk/commit/a52aadc9feb9b70d8e5e055b9ce522bdc271ad36))


### Chores

* add missing docstrings ([41ee635](https://github.com/RetellAI/retell-python-sdk/commit/41ee635d9f5c46ccdae09fdc41346a9d568dba10))

## 5.1.0 (2025-12-08)

Full Changelog: [v5.0.0...v5.1.0](https://github.com/RetellAI/retell-python-sdk/compare/v5.0.0...v5.1.0)

### Features

* **api:** api update ([3f73342](https://github.com/RetellAI/retell-python-sdk/commit/3f73342f75ea45da6e74c6a7a8253bcb43dc06a4))

## 5.0.0 (2025-12-05)

Full Changelog: [v4.65.0...v5.0.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.65.0...v5.0.0)

### ⚠ BREAKING CHANGES

* correctly set model alias fields

### Bug Fixes

* correctly set model alias fields ([fe59c0f](https://github.com/RetellAI/retell-python-sdk/commit/fe59c0f76295c26a03e371f689f9bda6fdc92e01))

## 4.65.0 (2025-12-04)

Full Changelog: [v4.64.0...v4.65.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.64.0...v4.65.0)

### Features

* **api:** api update ([dd110ea](https://github.com/RetellAI/retell-python-sdk/commit/dd110ea2893b8509c520284930a5c8dec7dfcb0d))

## 4.64.0 (2025-12-03)

Full Changelog: [v4.63.0...v4.64.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.63.0...v4.64.0)

### Features

* **api:** api update ([8321c5c](https://github.com/RetellAI/retell-python-sdk/commit/8321c5c408e486167d30ebf7b353737c1fb7cd9c))


### Chores

* update lockfile ([67c58aa](https://github.com/RetellAI/retell-python-sdk/commit/67c58aa211e84f0331814ac5095b132afdb5b8f3))

## 4.63.0 (2025-12-02)

Full Changelog: [v4.60.1...v4.63.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.60.1...v4.63.0)

### Features

* **api:** api update ([a147528](https://github.com/RetellAI/retell-python-sdk/commit/a14752869c5fa86b7234614e51734225cfae5b69))
* **api:** api update ([7e46a58](https://github.com/RetellAI/retell-python-sdk/commit/7e46a58e213dbb4da872590d294d28aaa6b63660))
* **api:** api update ([6f56e26](https://github.com/RetellAI/retell-python-sdk/commit/6f56e264c85e1b96969c86248500b24bb947670c))
* **api:** api update ([8aee10e](https://github.com/RetellAI/retell-python-sdk/commit/8aee10e0566455997c7873b3ff232e1ed7a237a3))


### Chores

* **deps:** mypy 1.18.1 has a regression, pin to 1.17 ([5c84059](https://github.com/RetellAI/retell-python-sdk/commit/5c84059b970eb0530509cba2e128f8997920d1b8))

## 4.60.1 (2025-11-28)

Full Changelog: [v4.60.0...v4.60.1](https://github.com/RetellAI/retell-python-sdk/compare/v4.60.0...v4.60.1)

### Bug Fixes

* ensure streams are always closed ([102420e](https://github.com/RetellAI/retell-python-sdk/commit/102420e885e9d61d057de541169521a31b095c35))

## 4.60.0 (2025-11-26)

Full Changelog: [v4.59.0...v4.60.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.59.0...v4.60.0)

### Features

* **api:** api update ([1298186](https://github.com/RetellAI/retell-python-sdk/commit/12981868be649f589d02c7c0ce235b12f43558b5))

## 4.59.0 (2025-11-26)

Full Changelog: [v4.58.0...v4.59.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.58.0...v4.59.0)

### Features

* **api:** api update ([9497b37](https://github.com/RetellAI/retell-python-sdk/commit/9497b37dc2941c39e05f5f6d4ade9f8b2a85e44b))
* **api:** api update ([8e3e786](https://github.com/RetellAI/retell-python-sdk/commit/8e3e7869bee87279ee0cb97cd842e9ae9febf94e))
* **api:** api update ([958289c](https://github.com/RetellAI/retell-python-sdk/commit/958289ce7ba9bede1a046fdbc1a6a7959bfd81a2))
* **api:** api update ([b2b9455](https://github.com/RetellAI/retell-python-sdk/commit/b2b94553d5fc20b6efa68b63b42ac27539004da6))


### Chores

* add Python 3.14 classifier and testing ([19db41b](https://github.com/RetellAI/retell-python-sdk/commit/19db41b3a6a9d77604fb06e60ad68aebf6351569))

## 4.58.0 (2025-11-21)

Full Changelog: [v4.57.0...v4.58.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.57.0...v4.58.0)

### Features

* **api:** api update ([c4c2576](https://github.com/RetellAI/retell-python-sdk/commit/c4c25764f32fcefc5556cf9f0a38a45383171bb1))
* **api:** api update ([daeaf48](https://github.com/RetellAI/retell-python-sdk/commit/daeaf4858c285a7951dad7aab5c16708a1a6eac0))
* **api:** api update ([976483f](https://github.com/RetellAI/retell-python-sdk/commit/976483feb499455f0cb68d78cbb174f8f799eb68))

## 4.57.0 (2025-11-14)

Full Changelog: [v4.56.0...v4.57.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.56.0...v4.57.0)

### Features

* **api:** api update ([8945e6b](https://github.com/RetellAI/retell-python-sdk/commit/8945e6bf185cfe9696ed4ce6576e3acc3750df81))
* **api:** api update ([8e40bd5](https://github.com/RetellAI/retell-python-sdk/commit/8e40bd550c1b52d698053f674ee150b9ba1a3cc3))
* **api:** api update ([3568431](https://github.com/RetellAI/retell-python-sdk/commit/35684317d8bde04c22fe91ef9c849a0abf72d473))
* **api:** api update ([35b1dc0](https://github.com/RetellAI/retell-python-sdk/commit/35b1dc0ef2aba54eb60b98a55e4ee3c1caeafaee))
* **api:** api update ([14663d1](https://github.com/RetellAI/retell-python-sdk/commit/14663d133d07d839e2d800563985d375454011d5))


### Bug Fixes

* compat with Python 3.14 ([849536b](https://github.com/RetellAI/retell-python-sdk/commit/849536bee0e2831d8c05e45d7829ccd61c3d3e8d))
* **compat:** update signatures of `model_dump` and `model_dump_json` for Pydantic v1 ([17f7ff5](https://github.com/RetellAI/retell-python-sdk/commit/17f7ff53bdadee805b3292a12453f6e1d1ccf420))


### Chores

* **package:** drop Python 3.8 support ([4867404](https://github.com/RetellAI/retell-python-sdk/commit/4867404155096db1f2783960753cf92ca1d31dd4))

## 4.56.0 (2025-11-05)

Full Changelog: [v4.55.0...v4.56.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.55.0...v4.56.0)

### Features

* **api:** api update ([ab156d8](https://github.com/RetellAI/retell-python-sdk/commit/ab156d888e27e0a68f6d9cc92f4fa71ffd701da3))
* **api:** api update ([9286214](https://github.com/RetellAI/retell-python-sdk/commit/9286214d209714acf3ce8a4e48cfcc07d241db8a))
* **api:** api update ([4cd5e95](https://github.com/RetellAI/retell-python-sdk/commit/4cd5e95cb8e3aef1e9fa1097d4acca8de8267391))
* **api:** api update ([2d20923](https://github.com/RetellAI/retell-python-sdk/commit/2d209232d0e6606bbe35d3ef0630a261febb9f41))


### Bug Fixes

* **client:** close streams without requiring full consumption ([9eef086](https://github.com/RetellAI/retell-python-sdk/commit/9eef086374c3a3847c5f7d1909d6a6f8551684d2))


### Chores

* **internal/tests:** avoid race condition with implicit client cleanup ([9f09ef1](https://github.com/RetellAI/retell-python-sdk/commit/9f09ef18f2591a5868e41521e6467ab1755453c3))
* **internal:** grammar fix (it's -&gt; its) ([9b05703](https://github.com/RetellAI/retell-python-sdk/commit/9b057033bfcab34bcd97035b6a7e92486053a99b))

## 4.55.0 (2025-10-29)

Full Changelog: [v4.54.0...v4.55.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.54.0...v4.55.0)

### Features

* **api:** api update ([40a22bb](https://github.com/RetellAI/retell-python-sdk/commit/40a22bb79f24eab69d4f2fb6ce136773659bc829))

## 4.54.0 (2025-10-23)

Full Changelog: [v4.53.0...v4.54.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.53.0...v4.54.0)

### Features

* **api:** api update ([d55f0e2](https://github.com/RetellAI/retell-python-sdk/commit/d55f0e239ed02a6b90ca5f3b15e03767841a5e3c))

## 4.53.0 (2025-10-22)

Full Changelog: [v4.52.0...v4.53.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.52.0...v4.53.0)

### Features

* **api:** api update ([0450d7b](https://github.com/RetellAI/retell-python-sdk/commit/0450d7b064ea552ed298d9a4d15d029d4a4a3e2f))
* **api:** api update ([754c7b6](https://github.com/RetellAI/retell-python-sdk/commit/754c7b6c897b6c8db4e5737499698335fc64d40d))

## 4.52.0 (2025-10-19)

Full Changelog: [v4.51.0...v4.52.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.51.0...v4.52.0)

### Features

* **api:** api update ([04d31f0](https://github.com/RetellAI/retell-python-sdk/commit/04d31f04c1a80449f4ca0a96ef2a3416cee61415))

## 4.51.0 (2025-10-19)

Full Changelog: [v4.50.0...v4.51.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.50.0...v4.51.0)

### Features

* **api:** api update ([aae4a99](https://github.com/RetellAI/retell-python-sdk/commit/aae4a990f84323fc8185ff81bf8b2419586c95e8))

## 4.50.0 (2025-10-19)

Full Changelog: [v4.49.0...v4.50.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.49.0...v4.50.0)

### Features

* **api:** api update ([8f9401f](https://github.com/RetellAI/retell-python-sdk/commit/8f9401f56d255b885af845966e1d5b2d46037a37))
* **api:** api update ([2e140f9](https://github.com/RetellAI/retell-python-sdk/commit/2e140f932d8aefba5012263a388e5f28bc769f6e))
* **api:** api update ([750603a](https://github.com/RetellAI/retell-python-sdk/commit/750603a0e4ce3497478d793f0f6bb4a82acb0e40))
* **api:** api update ([23d0271](https://github.com/RetellAI/retell-python-sdk/commit/23d0271e0120b33beb057d8b0317dc0f9ce748ac))


### Chores

* bump `httpx-aiohttp` version to 0.1.9 ([be21ea7](https://github.com/RetellAI/retell-python-sdk/commit/be21ea7c09a99de1442acfff7ebf208f522c52b7))

## 4.49.0 (2025-10-13)

Full Changelog: [v4.48.0...v4.49.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.48.0...v4.49.0)

### Features

* **api:** api update ([f61da0d](https://github.com/RetellAI/retell-python-sdk/commit/f61da0df6bbd9c83dbd526d6b0a370f269a495ab))
* **api:** api update ([b690a39](https://github.com/RetellAI/retell-python-sdk/commit/b690a39c1380b64c04b2eab685fb57247f935767))
* **api:** api update ([9171253](https://github.com/RetellAI/retell-python-sdk/commit/91712537911d12922ba06e1bb66c76c955cd1c2b))
* **api:** api update ([1944f6b](https://github.com/RetellAI/retell-python-sdk/commit/1944f6b140c57495507d664961e724100c099454))
* **api:** api update ([24b4692](https://github.com/RetellAI/retell-python-sdk/commit/24b46926518ef898da7b6ae8534cc38e33453611))


### Chores

* **internal:** detect missing future annotations with ruff ([9c3fa8a](https://github.com/RetellAI/retell-python-sdk/commit/9c3fa8a4896028473e97027ce2adaa311aa6282a))
* **tests:** disable tests with false negative ([7e9744e](https://github.com/RetellAI/retell-python-sdk/commit/7e9744ee187b802f612152905b08bbe84f2a1bc2))

## 4.48.0 (2025-09-24)

Full Changelog: [v4.47.0...v4.48.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.47.0...v4.48.0)

### Features

* **api:** api update ([8ea9eb8](https://github.com/RetellAI/retell-python-sdk/commit/8ea9eb869291c9270d4fd5b1cff771787a94276e))


### Chores

* do not install brew dependencies in ./scripts/bootstrap by default ([c72a7cd](https://github.com/RetellAI/retell-python-sdk/commit/c72a7cd68f311805d2eddfd8dd55a646ff2014ba))

## 4.47.0 (2025-09-18)

Full Changelog: [v4.46.0...v4.47.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.46.0...v4.47.0)

### Features

* **api:** api update ([159292a](https://github.com/RetellAI/retell-python-sdk/commit/159292a844d35c1b0d3f3e632a83ece6054d4708))
* **api:** api update ([6a36071](https://github.com/RetellAI/retell-python-sdk/commit/6a36071a37e75c6b08f83144527915cb2a4b2de4))


### Chores

* **internal:** update pydantic dependency ([20d9315](https://github.com/RetellAI/retell-python-sdk/commit/20d9315209de2175e4505bc3f0a7a30e3257bb0d))
* **tests:** simplify `get_platform` test ([4000fc1](https://github.com/RetellAI/retell-python-sdk/commit/4000fc195daff4166e2e8f6d98c65201f6b95050))
* **types:** change optional parameter type from NotGiven to Omit ([1b853b2](https://github.com/RetellAI/retell-python-sdk/commit/1b853b207b102db8f386311f6885c4b726a3ff54))

## 4.46.0 (2025-09-08)

Full Changelog: [v4.45.0...v4.46.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.45.0...v4.46.0)

### Features

* **api:** api update ([a7e6bd8](https://github.com/RetellAI/retell-python-sdk/commit/a7e6bd8b5736ae1be91d791e0978672b82db314a))
* **api:** api update ([4570790](https://github.com/RetellAI/retell-python-sdk/commit/4570790677746baf5ed6ebff4b42f69e747cedb1))

## 4.45.0 (2025-09-05)

Full Changelog: [v4.44.0...v4.45.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.44.0...v4.45.0)

### Features

* **api:** api update ([b86e4d4](https://github.com/RetellAI/retell-python-sdk/commit/b86e4d40e772dbf01713db2e5d3cca2ba0ba41e8))
* **api:** api update ([edba866](https://github.com/RetellAI/retell-python-sdk/commit/edba8668341a6ba0e239685de6b25c825c47cea9))

## 4.44.0 (2025-09-04)

Full Changelog: [v4.43.0...v4.44.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.43.0...v4.44.0)

### Features

* **api:** api update ([c6879b3](https://github.com/RetellAI/retell-python-sdk/commit/c6879b3f094485beb20ac72afd059194d2cecefe))
* **api:** api update ([c3b128e](https://github.com/RetellAI/retell-python-sdk/commit/c3b128e5680a7501a1cc04369805bb851b724449))
* improve future compat with pydantic v3 ([286040d](https://github.com/RetellAI/retell-python-sdk/commit/286040d7d843ad3872ef0a48f3d85ddae1fbe47b))


### Chores

* **internal:** move mypy configurations to `pyproject.toml` file ([7d6ee2f](https://github.com/RetellAI/retell-python-sdk/commit/7d6ee2ff09ab298ad2d1e6b64348a59f65f0b813))

## 4.43.0 (2025-09-03)

Full Changelog: [v4.42.0...v4.43.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.42.0...v4.43.0)

### Features

* **api:** api update ([6b30fb3](https://github.com/RetellAI/retell-python-sdk/commit/6b30fb37a58d5b8d45d30975125c4c0d9720fb4e))
* **api:** api update ([324eb87](https://github.com/RetellAI/retell-python-sdk/commit/324eb871083560734e6dccbef898fa9d5d179cd7))
* **api:** api update ([9cfee57](https://github.com/RetellAI/retell-python-sdk/commit/9cfee57d5f2d7962d6958a734b3d8aa41a64405e))
* **api:** api update ([10ba7e3](https://github.com/RetellAI/retell-python-sdk/commit/10ba7e3bbe59dd698a9ca0f9d0197b106aec43b6))
* **api:** api update ([ecf0110](https://github.com/RetellAI/retell-python-sdk/commit/ecf01106c277768208356af456ca6c0fd51e309f))
* **api:** api update ([f84076d](https://github.com/RetellAI/retell-python-sdk/commit/f84076d775cc55964ba66b7f4dc97654e5614380))
* **api:** api update ([84cd5e8](https://github.com/RetellAI/retell-python-sdk/commit/84cd5e83e0cd1cc033a751de0812dd36265a2e3f))
* **api:** api update ([df43c8e](https://github.com/RetellAI/retell-python-sdk/commit/df43c8ef51563c1185d5f70bbebfa1b4dd837061))
* **api:** api update ([ebf30e3](https://github.com/RetellAI/retell-python-sdk/commit/ebf30e3ded6a3e39590e26e41d10d19f0446c8d4))
* **api:** api update ([c9bdc33](https://github.com/RetellAI/retell-python-sdk/commit/c9bdc33162e1d65906e65850a76ab6ff533f9778))
* **api:** api update ([7deebf0](https://github.com/RetellAI/retell-python-sdk/commit/7deebf0c74920695a33b2fab02c39d5e1f3432eb))
* **api:** api update ([5a8688b](https://github.com/RetellAI/retell-python-sdk/commit/5a8688b8958056b99594b66fbf02b4910c4f8669))
* **api:** api update ([f476cf6](https://github.com/RetellAI/retell-python-sdk/commit/f476cf6ef594eece7a371e4adf6c85493fc6e520))
* **api:** api update ([f73e52d](https://github.com/RetellAI/retell-python-sdk/commit/f73e52defbbddf6a115e5df24bbd756ee1bd8361))
* **api:** api update ([6254374](https://github.com/RetellAI/retell-python-sdk/commit/62543744add93c8ff3fef0ddec855f003c6eb810))
* **types:** replace List[str] with SequenceNotStr in params ([e97ba63](https://github.com/RetellAI/retell-python-sdk/commit/e97ba63a6f2d4944571b25d7116c55d3c2c5e922))


### Bug Fixes

* avoid newer type syntax ([69b92a2](https://github.com/RetellAI/retell-python-sdk/commit/69b92a2bc1b41c02115125bbc0984717d55ae140))
* **tests:** update to use correct value ([5db35b9](https://github.com/RetellAI/retell-python-sdk/commit/5db35b9491976692f7aed919f988b41c6980001b))


### Chores

* **internal:** add Sequence related utils ([0aa4198](https://github.com/RetellAI/retell-python-sdk/commit/0aa4198ae5c8e2ba7fa67b1678121c862e2b42e4))
* **internal:** change ci workflow machines ([cb120b5](https://github.com/RetellAI/retell-python-sdk/commit/cb120b574f10b4e2ae1be7ef0455acdcc7a1e4bc))
* **internal:** update pyright exclude list ([2cb0b1f](https://github.com/RetellAI/retell-python-sdk/commit/2cb0b1f167fb330b08363f2b760ac319cb62e63e))
* update github action ([1e29de2](https://github.com/RetellAI/retell-python-sdk/commit/1e29de2af0b08a20a316c39f5c5f6c2addb722f8))

## 4.42.0 (2025-08-15)

Full Changelog: [v4.41.0...v4.42.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.41.0...v4.42.0)

### Features

* **api:** api update ([90b632b](https://github.com/RetellAI/retell-python-sdk/commit/90b632bda4c1f6c6b40b9fd5cfc5b5eee58508f4))

## 4.41.0 (2025-08-12)

Full Changelog: [v4.40.0...v4.41.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.40.0...v4.41.0)

### Features

* **api:** api update ([c2ec5de](https://github.com/RetellAI/retell-python-sdk/commit/c2ec5de4abc373d385a5021a5631171cfe252e86))
* **client:** support file upload requests ([9b6b79d](https://github.com/RetellAI/retell-python-sdk/commit/9b6b79d1e25a59da411c490b1d2c5747759adbcd))


### Chores

* **internal:** fix ruff target version ([78b33c4](https://github.com/RetellAI/retell-python-sdk/commit/78b33c4a563db13b6aaebd2edc646ac853c33888))
* **internal:** update comment in script ([ddf00a4](https://github.com/RetellAI/retell-python-sdk/commit/ddf00a45ddd71e51bc2edb9cf8276d536dc42699))
* update @stainless-api/prism-cli to v5.15.0 ([ebb9f1d](https://github.com/RetellAI/retell-python-sdk/commit/ebb9f1d44b224a0963d44dadacf17324f5323205))

## 4.40.0 (2025-07-30)

Full Changelog: [v4.39.0...v4.40.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.39.0...v4.40.0)

### Features

* **api:** api update ([7885078](https://github.com/RetellAI/retell-python-sdk/commit/7885078eddff560d7f332c2d44cc2cf13e0f3fef))
* **api:** api update ([1bae255](https://github.com/RetellAI/retell-python-sdk/commit/1bae255bb0db00e0ff0a24c86c58096ff52c2caf))
* **api:** api update ([cdf6604](https://github.com/RetellAI/retell-python-sdk/commit/cdf6604d2a0f1ab108439879730e8df5d7745745))
* **api:** api update ([1f7e4fb](https://github.com/RetellAI/retell-python-sdk/commit/1f7e4fbd433d1f5a62fb5755eb21fa89c0e2d949))
* **api:** api update ([03cf7a0](https://github.com/RetellAI/retell-python-sdk/commit/03cf7a003bcd572eb6932b9f1a99bf040d4dc99a))


### Bug Fixes

* **parsing:** parse extra field types ([0503bfc](https://github.com/RetellAI/retell-python-sdk/commit/0503bfc911dc7155229ee4245311f2650b113881))


### Chores

* **project:** add settings file for vscode ([b4c019f](https://github.com/RetellAI/retell-python-sdk/commit/b4c019fccedfc693b00b750af5c18901110d8f37))

## 4.39.0 (2025-07-21)

Full Changelog: [v4.38.0...v4.39.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.38.0...v4.39.0)

### Features

* **api:** api update ([86775d4](https://github.com/RetellAI/retell-python-sdk/commit/86775d4c13308bb97db33b6eb261d34a27efbd46))
* **api:** api update ([7939f60](https://github.com/RetellAI/retell-python-sdk/commit/7939f600161efb54058cfc035d94043fd75ad726))


### Bug Fixes

* **client:** don't send Content-Type header on GET requests ([54566d1](https://github.com/RetellAI/retell-python-sdk/commit/54566d1a5c3f4bccbb0f6826d201e9c6bb589446))
* **parsing:** correctly handle nested discriminated unions ([4ca9fcc](https://github.com/RetellAI/retell-python-sdk/commit/4ca9fcccee3ac0ed3409c0229c0c88efadc0fc9f))
* **parsing:** ignore empty metadata ([362b16b](https://github.com/RetellAI/retell-python-sdk/commit/362b16ba249d4df2ff8c78d47bc76901e5596a18))


### Chores

* **internal:** bump pinned h11 dep ([c1cfc1c](https://github.com/RetellAI/retell-python-sdk/commit/c1cfc1ceeb67147383013012d8287f02207d30a9))
* **package:** mark python 3.13 as supported ([4db522f](https://github.com/RetellAI/retell-python-sdk/commit/4db522f58093d261e83dd3b2f404250bbd156d49))
* **readme:** fix version rendering on pypi ([1573527](https://github.com/RetellAI/retell-python-sdk/commit/1573527151ce922f246c740f74b8e0bee54dd6f1))

## 4.38.0 (2025-07-02)

Full Changelog: [v4.37.1...v4.38.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.37.1...v4.38.0)

### Features

* **api:** api update ([25edea7](https://github.com/RetellAI/retell-python-sdk/commit/25edea7f04f41871cc1f26d00960a78f3e74cbac))
* **api:** api update ([85a2b2b](https://github.com/RetellAI/retell-python-sdk/commit/85a2b2b2527667ff7e82d577c5e312f34e796190))


### Chores

* **ci:** change upload type ([051599e](https://github.com/RetellAI/retell-python-sdk/commit/051599e1fcd3abc3ef33c79b4e7cbba282da648c))

## 4.37.1 (2025-06-30)

Full Changelog: [v4.37.0...v4.37.1](https://github.com/RetellAI/retell-python-sdk/compare/v4.37.0...v4.37.1)

### Bug Fixes

* type errors in webhook tests ([f99c778](https://github.com/RetellAI/retell-python-sdk/commit/f99c77843bbb5b1e5f3a0e2c878414ad74b3aefe))

## 4.37.0 (2025-06-29)

Full Changelog: [v4.36.0...v4.37.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.36.0...v4.37.0)

### Features

* **api:** api update ([95c3188](https://github.com/RetellAI/retell-python-sdk/commit/95c3188963aee89f451b3afd5b976ed2a222bd96))
* **api:** api update ([8231ac4](https://github.com/RetellAI/retell-python-sdk/commit/8231ac42d5758c5e9a211884222caddb43544c04))
* **api:** api update ([a4f71a1](https://github.com/RetellAI/retell-python-sdk/commit/a4f71a144677a3d9046cdfea1928a1683bce248a))
* **api:** api update ([9771f59](https://github.com/RetellAI/retell-python-sdk/commit/9771f599c1798c95828a9582c8d460723facd5d3))
* **api:** api update ([0703f82](https://github.com/RetellAI/retell-python-sdk/commit/0703f822fa8c51efe5cb0ca70174d8dacadc985a))
* **api:** api update ([2a5ba8b](https://github.com/RetellAI/retell-python-sdk/commit/2a5ba8bd792e3c10ec7ac0ca5025f300a06fe311))
* **api:** api update ([3600f4c](https://github.com/RetellAI/retell-python-sdk/commit/3600f4cf8833658591ef72e58e33df57dc223eb4))
* **api:** api update ([e33361b](https://github.com/RetellAI/retell-python-sdk/commit/e33361bc15fc80a3fcbb9be089742f7dfda7568b))
* **api:** api update ([15b8af3](https://github.com/RetellAI/retell-python-sdk/commit/15b8af3658b36e040a21fc5be3c28d2e3a45bf79))
* **client:** add support for aiohttp ([c3c2840](https://github.com/RetellAI/retell-python-sdk/commit/c3c2840e285d73c451f0a4e18ffcdf6d7bdff06a))


### Bug Fixes

* **ci:** correct conditional ([3a5605f](https://github.com/RetellAI/retell-python-sdk/commit/3a5605f8876535b1b8ee4b61d018afeaa6b21fdb))
* **ci:** release-doctor — report correct token name ([cced89c](https://github.com/RetellAI/retell-python-sdk/commit/cced89c6e18c338a66051764fdbcd7cd8decbba4))
* **tests:** fix: tests which call HTTP endpoints directly with the example parameters ([82eb666](https://github.com/RetellAI/retell-python-sdk/commit/82eb66606315b29827250d1db55cbc8d1201a770))


### Chores

* **ci:** enable for pull requests ([3255f4a](https://github.com/RetellAI/retell-python-sdk/commit/3255f4a2a7e57ae4dfc3e704c1895ca76d6eaeb4))
* **ci:** only run for pushes and fork pull requests ([619e43a](https://github.com/RetellAI/retell-python-sdk/commit/619e43a84070a10d57973a7d79d33131e639f2fa))
* **internal:** update conftest.py ([56ff61e](https://github.com/RetellAI/retell-python-sdk/commit/56ff61e8c2a353faf6b668d40b7ea96d57576789))
* **readme:** update badges ([faaed6a](https://github.com/RetellAI/retell-python-sdk/commit/faaed6a89f513e4de848ca569140f15989ec84f3))
* **tests:** add tests for httpx client instantiation & proxies ([f055bdf](https://github.com/RetellAI/retell-python-sdk/commit/f055bdf00ae2ab8d39684fd7674ac04845858170))
* **tests:** skip some failing tests on the latest python versions ([8273205](https://github.com/RetellAI/retell-python-sdk/commit/827320564ec4a33ce33e5b30ca155dd83fb3f324))


### Documentation

* **client:** fix httpx.Timeout documentation reference ([bbbf5ce](https://github.com/RetellAI/retell-python-sdk/commit/bbbf5ceee0d1f5ea5578fe22d5a5046afd17e925))

## 4.36.0 (2025-06-16)

Full Changelog: [v4.35.0...v4.36.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.35.0...v4.36.0)

### Features

* **api:** api update ([0be9c03](https://github.com/RetellAI/retell-python-sdk/commit/0be9c032db665b2f7b092e0aa505ed57f6ed5da8))

## 4.35.0 (2025-06-13)

Full Changelog: [v4.34.0...v4.35.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.34.0...v4.35.0)

### Features

* **api:** api update ([cd5addb](https://github.com/RetellAI/retell-python-sdk/commit/cd5addb4641d3c136faf19b5b500f20d17ff0e6c))
* **api:** api update ([d56f39e](https://github.com/RetellAI/retell-python-sdk/commit/d56f39e79341c0af2e54d68aea298465ae9c290b))
* **api:** api update ([abd1558](https://github.com/RetellAI/retell-python-sdk/commit/abd155800da17746a7617342f7f85c40c70d48fe))


### Bug Fixes

* **client:** correctly parse binary response | stream ([6ea3bc6](https://github.com/RetellAI/retell-python-sdk/commit/6ea3bc69ddc6e5852a1563a232a427d980f03128))


### Chores

* **tests:** run tests in parallel ([0e2b1e4](https://github.com/RetellAI/retell-python-sdk/commit/0e2b1e44f3a3e6cd044bfd66d0fe6c1b4a1dfa54))

## 4.34.0 (2025-06-11)

Full Changelog: [v4.33.0...v4.34.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.33.0...v4.34.0)

### Features

* **api:** api update ([c141937](https://github.com/RetellAI/retell-python-sdk/commit/c1419375a721b271fe86806aad499deab7ef81d3))
* **api:** api update ([8f76d19](https://github.com/RetellAI/retell-python-sdk/commit/8f76d19d499df917abf861c79e1f92a9d95a419c))
* **api:** api update ([80cfbfb](https://github.com/RetellAI/retell-python-sdk/commit/80cfbfb0c62135ecefc7cd92ea5829bbedd99881))
* **api:** api update ([e52831a](https://github.com/RetellAI/retell-python-sdk/commit/e52831aeb49967506a1daf1b06b034368c11d865))
* **api:** api update ([8f88a3c](https://github.com/RetellAI/retell-python-sdk/commit/8f88a3cd122c43793888cda86c20e4a3d0fa2095))
* **api:** api update ([b2df68b](https://github.com/RetellAI/retell-python-sdk/commit/b2df68b78027f5d760b06292591ba7a1ca6a9bce))
* **api:** api update ([8053323](https://github.com/RetellAI/retell-python-sdk/commit/8053323dbb47fef685a662767ae329d0a382cbc0))
* **api:** api update ([35b025b](https://github.com/RetellAI/retell-python-sdk/commit/35b025bc9aa7bdc628be6b831f03745097a57023))

## 4.33.0 (2025-06-04)

Full Changelog: [v4.32.0...v4.33.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.32.0...v4.33.0)

### Features

* **api:** api update ([dd7af99](https://github.com/RetellAI/retell-python-sdk/commit/dd7af99acba77ffed717d0e5011e57e92ce9debd))
* **api:** api update ([fb2e772](https://github.com/RetellAI/retell-python-sdk/commit/fb2e7725c80906892687f2b78c4fdcfa659fe984))
* **api:** api update ([323a83f](https://github.com/RetellAI/retell-python-sdk/commit/323a83f10f58d907ba1efc8fabdb4fb3a9ccbdc2))
* **api:** api update ([c642329](https://github.com/RetellAI/retell-python-sdk/commit/c6423291f5d23bfa14e652216489828c484ee94f))
* **api:** api update ([b4a0386](https://github.com/RetellAI/retell-python-sdk/commit/b4a03868e6fddb84c6e8188d9726f89b451cb0ce))
* **api:** api update ([792c706](https://github.com/RetellAI/retell-python-sdk/commit/792c706eafe63afbe41406a658d1f905a233d0b4))
* **client:** add follow_redirects request option ([2588c21](https://github.com/RetellAI/retell-python-sdk/commit/2588c217e52353aa446fa8ac4afb02f41a561c01))


### Chores

* **docs:** remove reference to rye shell ([8b4f0b8](https://github.com/RetellAI/retell-python-sdk/commit/8b4f0b804bbcede54c53e8ae63600fd6058f47e4))
* **docs:** remove unnecessary param examples ([b07cd50](https://github.com/RetellAI/retell-python-sdk/commit/b07cd50231c2da29ec2ec1a6fadee50b19ad0186))

## 4.32.0 (2025-05-26)

Full Changelog: [v4.31.0...v4.32.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.31.0...v4.32.0)

### Features

* **api:** api update ([59e4d5a](https://github.com/RetellAI/retell-python-sdk/commit/59e4d5a864c6e028437f5f15619aabad7d18b445))
* **api:** api update ([887256f](https://github.com/RetellAI/retell-python-sdk/commit/887256f2b38d8f6ed6a77d9855a39bc9ee53558f))

## 4.31.0 (2025-05-22)

Full Changelog: [v4.30.0...v4.31.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.30.0...v4.31.0)

### Features

* **api:** api update ([23a1a74](https://github.com/RetellAI/retell-python-sdk/commit/23a1a741da36c5507778680f56589600434e6f2b))


### Chores

* **docs:** grammar improvements ([1150ae2](https://github.com/RetellAI/retell-python-sdk/commit/1150ae23ac16b8753db1b460848b568b6dbb7f98))

## 4.30.0 (2025-05-15)

Full Changelog: [v4.29.0...v4.30.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.29.0...v4.30.0)

### Features

* **api:** api update ([9c52508](https://github.com/RetellAI/retell-python-sdk/commit/9c52508ca3972d3c48bf0f1217a58e5d02c65c0c))


### Chores

* **ci:** fix installation instructions ([d75d40d](https://github.com/RetellAI/retell-python-sdk/commit/d75d40d8cf7b23a5188ea5761b3b0a961d1105dd))
* **ci:** upload sdks to package manager ([8f88bea](https://github.com/RetellAI/retell-python-sdk/commit/8f88bea75df6f3089c59fd5ff2524fef130284c3))

## 4.29.0 (2025-05-14)

Full Changelog: [v4.28.0...v4.29.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.28.0...v4.29.0)

### Features

* **api:** api update ([3f6509c](https://github.com/RetellAI/retell-python-sdk/commit/3f6509cf38b6f1f3cb73b0d8bb918edb54c383ba))
* **api:** api update ([dc02872](https://github.com/RetellAI/retell-python-sdk/commit/dc028721305eec0c8c6126ac795011b07c6d82cd))
* **api:** api update ([4e2edb1](https://github.com/RetellAI/retell-python-sdk/commit/4e2edb1f2d4b9aa1116e31d546b005f1d03b1b48))
* **api:** api update ([3cb87df](https://github.com/RetellAI/retell-python-sdk/commit/3cb87df96dfce683feaa0a4a3b8d7285da07678b))
* **api:** api update ([fb974a7](https://github.com/RetellAI/retell-python-sdk/commit/fb974a7a9f4367f3146443b7d484997791f40639))
* **api:** api update ([84bc6f9](https://github.com/RetellAI/retell-python-sdk/commit/84bc6f9064fe0272f3e71a0963ae7f17c92672ff))
* **api:** api update ([f4a83f3](https://github.com/RetellAI/retell-python-sdk/commit/f4a83f3ec4a359547cc08917fc2277b8b4663fb6))


### Bug Fixes

* **package:** support direct resource imports ([94bf9a5](https://github.com/RetellAI/retell-python-sdk/commit/94bf9a5e4e91f44902d777683498b82bdba1a691))


### Chores

* **internal:** avoid errors for isinstance checks on proxies ([ae0efc9](https://github.com/RetellAI/retell-python-sdk/commit/ae0efc9c584268ba9bfd7b5a3681145a97322133))

## 4.28.0 (2025-04-28)

Full Changelog: [v4.27.0...v4.28.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.27.0...v4.28.0)

### Features

* **api:** api update ([7209868](https://github.com/RetellAI/retell-python-sdk/commit/720986890a8507d13899991f36d15579c5e0b9d3))
* **api:** api update ([3e5dcb9](https://github.com/RetellAI/retell-python-sdk/commit/3e5dcb923f8d33e884de34a1318d2fce12a69a3a))
* **api:** api update ([39bff7c](https://github.com/RetellAI/retell-python-sdk/commit/39bff7cc6167ce97eb8ad4c4ca3d09bd8764a75f))
* **api:** api update ([b5a06e9](https://github.com/RetellAI/retell-python-sdk/commit/b5a06e91f50360e0c0bb1fc1781fcd969e8bf048))


### Bug Fixes

* **pydantic v1:** more robust ModelField.annotation check ([55b27a8](https://github.com/RetellAI/retell-python-sdk/commit/55b27a85de8ee14c8526efeaeebaa49d74dacff8))
* **tests:** skip unsupported test failure ([4b84d08](https://github.com/RetellAI/retell-python-sdk/commit/4b84d0840d58854e82f52f827eb78d01af451388))


### Chores

* broadly detect json family of content-type headers ([fec9a6a](https://github.com/RetellAI/retell-python-sdk/commit/fec9a6a1c287d3bb13bd1635e087be4011afb50e))
* **ci:** add timeout thresholds for CI jobs ([ca60ef4](https://github.com/RetellAI/retell-python-sdk/commit/ca60ef4277816a35d2c90f03d2daff0ba82d259e))
* **ci:** only use depot for staging repos ([d50e8a6](https://github.com/RetellAI/retell-python-sdk/commit/d50e8a65d3aabd49f3c4234e9e1e96b27d0677c7))
* **ci:** run on more branches and use depot runners ([28cc47c](https://github.com/RetellAI/retell-python-sdk/commit/28cc47c7636e367b86db66859f8ce753f7f420ed))
* **internal:** fix list file params ([70b1c71](https://github.com/RetellAI/retell-python-sdk/commit/70b1c71441bd11e0fdd06a772db93a7fa4f5db42))
* **internal:** import reformatting ([41140c3](https://github.com/RetellAI/retell-python-sdk/commit/41140c3a54597b06dc6b2c2331b9f45f0716c782))
* **internal:** minor formatting changes ([12f8012](https://github.com/RetellAI/retell-python-sdk/commit/12f80126dfcd2298064780a03a22a0cbf9eb5699))
* **internal:** refactor retries to not use recursion ([01f6688](https://github.com/RetellAI/retell-python-sdk/commit/01f6688d5ce6dc10626843e99a69ba89c81e2e7d))
* **internal:** update models test ([f3443df](https://github.com/RetellAI/retell-python-sdk/commit/f3443dfabd37ffb641707df5158334af96dc9b96))

## 4.27.0 (2025-04-17)

Full Changelog: [v4.26.0...v4.27.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.26.0...v4.27.0)

### Features

* **api:** api update ([e48d351](https://github.com/RetellAI/retell-python-sdk/commit/e48d351c32d4eb9eac5576b307f08bf12d1b8509))

## 4.26.0 (2025-04-16)

Full Changelog: [v4.25.0...v4.26.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.25.0...v4.26.0)

### Features

* **api:** api update ([2d16641](https://github.com/RetellAI/retell-python-sdk/commit/2d166415ab5e4ece0330373ea2ebb9f98ea491df))
* **api:** api update ([0afbfe6](https://github.com/RetellAI/retell-python-sdk/commit/0afbfe6ed6d7788049f245b8924ee987534134d9))
* **api:** api update ([c1a1694](https://github.com/RetellAI/retell-python-sdk/commit/c1a169403dba8827c563ec0c94a19c8840ba80c9))


### Bug Fixes

* **perf:** optimize some hot paths ([cdf7ff2](https://github.com/RetellAI/retell-python-sdk/commit/cdf7ff2bf99325bb69644893019cd6e63d4790b8))
* **perf:** skip traversing types for NotGiven values ([a5d9069](https://github.com/RetellAI/retell-python-sdk/commit/a5d9069d9c2c0a0f4bbf596bf0cbf1915fc50a50))


### Chores

* **client:** minor internal fixes ([e3b004c](https://github.com/RetellAI/retell-python-sdk/commit/e3b004c45f0248548fb3432b3f44a4b6728fd25c))
* **internal:** base client updates ([57475f6](https://github.com/RetellAI/retell-python-sdk/commit/57475f6e038cc1efc1c2e50cf9bfaea9c025d90f))
* **internal:** bump pyright version ([7627186](https://github.com/RetellAI/retell-python-sdk/commit/76271860a6ad29276ea95e897bfdd1a91142a585))
* **internal:** update pyright settings ([a211c52](https://github.com/RetellAI/retell-python-sdk/commit/a211c529d199ce449924d422d16fe14eedf9e47c))
* update tests ([056ec2a](https://github.com/RetellAI/retell-python-sdk/commit/056ec2acad0e119195a75711cac8f8971efbaa73))
* update tests ([52c5253](https://github.com/RetellAI/retell-python-sdk/commit/52c52537b775efdbdd9ae906307eb858ecba2edb))

## 4.25.0 (2025-04-10)

Full Changelog: [v4.24.0...v4.25.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.24.0...v4.25.0)

### Features

* **api:** api update ([c1f4244](https://github.com/RetellAI/retell-python-sdk/commit/c1f4244017b8c1ac99b34611bcdd16ec0b8104c5))


### Chores

* **internal:** expand CI branch coverage ([#340](https://github.com/RetellAI/retell-python-sdk/issues/340)) ([4b912cc](https://github.com/RetellAI/retell-python-sdk/commit/4b912cc7e93454a43ddd56c35caed901b9bcd645))
* **internal:** reduce CI branch coverage ([7747875](https://github.com/RetellAI/retell-python-sdk/commit/7747875d10604c536731229454bcc0f8b8607ab7))
* **internal:** slight transform perf improvement ([#337](https://github.com/RetellAI/retell-python-sdk/issues/337)) ([4b10a27](https://github.com/RetellAI/retell-python-sdk/commit/4b10a27b02aa792f1b377bcdebee0bad346c48a3))
* **tests:** improve enum examples ([#339](https://github.com/RetellAI/retell-python-sdk/issues/339)) ([986021c](https://github.com/RetellAI/retell-python-sdk/commit/986021c4b9f82e06bf1db5ba4e4e0494d6713dc6))

## 4.24.0 (2025-04-06)

Full Changelog: [v4.23.0...v4.24.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.23.0...v4.24.0)

### Features

* **api:** api update ([#334](https://github.com/RetellAI/retell-python-sdk/issues/334)) ([0019c0e](https://github.com/RetellAI/retell-python-sdk/commit/0019c0e6c3a52591a466f901c041c0105cd6dd7b))

## 4.23.0 (2025-04-04)

Full Changelog: [v4.22.0...v4.23.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.22.0...v4.23.0)

### Features

* **api:** api update ([#330](https://github.com/RetellAI/retell-python-sdk/issues/330)) ([fdfadac](https://github.com/RetellAI/retell-python-sdk/commit/fdfadacff54426218a65650844a101caf6e06380))
* **api:** api update ([#332](https://github.com/RetellAI/retell-python-sdk/issues/332)) ([c0a7c6c](https://github.com/RetellAI/retell-python-sdk/commit/c0a7c6cd93bb4a240e4d5d6b339e3a2ad9a80d10))


### Chores

* fix typos ([#328](https://github.com/RetellAI/retell-python-sdk/issues/328)) ([a37c6d7](https://github.com/RetellAI/retell-python-sdk/commit/a37c6d76ebad41e19a4b71cf1f8e33e7753bd41d))

## 4.22.0 (2025-03-18)

Full Changelog: [v4.21.2...v4.22.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.21.2...v4.22.0)

### Features

* **api:** api update ([#325](https://github.com/RetellAI/retell-python-sdk/issues/325)) ([c20ace8](https://github.com/RetellAI/retell-python-sdk/commit/c20ace8e3c31161dfcfa441c02cf6489b3c59aa2))

## 4.21.2 (2025-03-17)

Full Changelog: [v4.21.1...v4.21.2](https://github.com/RetellAI/retell-python-sdk/compare/v4.21.1...v4.21.2)

### Bug Fixes

* **ci:** ensure pip is always available ([#322](https://github.com/RetellAI/retell-python-sdk/issues/322)) ([64ac22a](https://github.com/RetellAI/retell-python-sdk/commit/64ac22a6cbe2a2b8d3f4090a7e3d0d87d9eb73e0))
* **ci:** remove publishing patch ([#323](https://github.com/RetellAI/retell-python-sdk/issues/323)) ([800e99c](https://github.com/RetellAI/retell-python-sdk/commit/800e99c13b0b728d35b4ae6f37871c6370f4ceda))
* **types:** handle more discriminated union shapes ([#321](https://github.com/RetellAI/retell-python-sdk/issues/321)) ([c03eaa0](https://github.com/RetellAI/retell-python-sdk/commit/c03eaa0eded525d9e04eb22671c0d99c2a626ab0))


### Chores

* **internal:** bump rye to 0.44.0 ([#319](https://github.com/RetellAI/retell-python-sdk/issues/319)) ([b068185](https://github.com/RetellAI/retell-python-sdk/commit/b068185a95252ea4913748e0d4656cec32554e17))
* **internal:** codegen related update ([#320](https://github.com/RetellAI/retell-python-sdk/issues/320)) ([e8169d9](https://github.com/RetellAI/retell-python-sdk/commit/e8169d993f1b7aaca2462e318ffd703f279f73be))
* **internal:** remove extra empty newlines ([#317](https://github.com/RetellAI/retell-python-sdk/issues/317)) ([11a4546](https://github.com/RetellAI/retell-python-sdk/commit/11a4546e1c69a58175eb22ae9dc8b7b15878871b))

## 4.21.1 (2025-03-12)

Full Changelog: [v4.21.0...v4.21.1](https://github.com/RetellAI/retell-python-sdk/compare/v4.21.0...v4.21.1)

### Chores

* loosen up httpx constraint ([92ba3dd](https://github.com/RetellAI/retell-python-sdk/commit/92ba3dd81117ae812393cd10a0af8782dc7b3246))


### Documentation

* revise readme docs about nested params ([#313](https://github.com/RetellAI/retell-python-sdk/issues/313)) ([d6120fa](https://github.com/RetellAI/retell-python-sdk/commit/d6120fa8df8d941a4af199d85e164d6bb8fb5dda))

## 4.21.0 (2025-03-09)

Full Changelog: [v4.20.0...v4.21.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.20.0...v4.21.0)

### Features

* **api:** api update ([#303](https://github.com/RetellAI/retell-python-sdk/issues/303)) ([b9d83bf](https://github.com/RetellAI/retell-python-sdk/commit/b9d83bfec8b48b31069aa91e18f65682cbb8133f))
* **api:** api update ([#309](https://github.com/RetellAI/retell-python-sdk/issues/309)) ([b65bd4e](https://github.com/RetellAI/retell-python-sdk/commit/b65bd4e58bf01edaccab7c32155258128840da03))
* **api:** api update ([#310](https://github.com/RetellAI/retell-python-sdk/issues/310)) ([05dc8b2](https://github.com/RetellAI/retell-python-sdk/commit/05dc8b20e64d5654785945bdfb3dd8ac52e6fabc))
* **api:** api update ([#311](https://github.com/RetellAI/retell-python-sdk/issues/311)) ([699d602](https://github.com/RetellAI/retell-python-sdk/commit/699d602b996043592a3f3d08c4ff43bac8f3428e))


### Chores

* **docs:** update client docstring ([#306](https://github.com/RetellAI/retell-python-sdk/issues/306)) ([8b71f84](https://github.com/RetellAI/retell-python-sdk/commit/8b71f84f8012b4f7c62bd18378e81d260468f073))
* **internal:** codegen related update ([#308](https://github.com/RetellAI/retell-python-sdk/issues/308)) ([885b3de](https://github.com/RetellAI/retell-python-sdk/commit/885b3ded2b8cdfa72174eb6f8c0ef039ebc88039))


### Documentation

* update URLs from stainlessapi.com to stainless.com ([#305](https://github.com/RetellAI/retell-python-sdk/issues/305)) ([f37bd78](https://github.com/RetellAI/retell-python-sdk/commit/f37bd78982c188dc079665c77ac56b0489515df4))

## 4.20.0 (2025-02-25)

Full Changelog: [v4.19.0...v4.20.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.19.0...v4.20.0)

### Features

* **api:** api update ([#290](https://github.com/RetellAI/retell-python-sdk/issues/290)) ([7a9f3b6](https://github.com/RetellAI/retell-python-sdk/commit/7a9f3b671fd706481bee7bfb93b22e928a572168))
* **api:** api update ([#293](https://github.com/RetellAI/retell-python-sdk/issues/293)) ([b44b4a7](https://github.com/RetellAI/retell-python-sdk/commit/b44b4a7c60bd36356215d3d65c6a2c6b53d72da5))
* **api:** api update ([#295](https://github.com/RetellAI/retell-python-sdk/issues/295)) ([517cb44](https://github.com/RetellAI/retell-python-sdk/commit/517cb446dd3bbbee5b135e9d2de3b914989890ca))
* **api:** api update ([#296](https://github.com/RetellAI/retell-python-sdk/issues/296)) ([0275240](https://github.com/RetellAI/retell-python-sdk/commit/02752405df39ae7129419093e1a1307d891bb379))
* **api:** api update ([#299](https://github.com/RetellAI/retell-python-sdk/issues/299)) ([b4a62b6](https://github.com/RetellAI/retell-python-sdk/commit/b4a62b6d28e9865d1be7b19c6e6f0ef6750318b2))
* **api:** api update ([#300](https://github.com/RetellAI/retell-python-sdk/issues/300)) ([5848752](https://github.com/RetellAI/retell-python-sdk/commit/584875228384879978b1f164a88efbd25ea440b8))
* **client:** allow passing `NotGiven` for body ([#297](https://github.com/RetellAI/retell-python-sdk/issues/297)) ([4ee0ba9](https://github.com/RetellAI/retell-python-sdk/commit/4ee0ba9ed6438cf540c6280372eeefdadba91003))


### Bug Fixes

* asyncify on non-asyncio runtimes ([#294](https://github.com/RetellAI/retell-python-sdk/issues/294)) ([0808f3f](https://github.com/RetellAI/retell-python-sdk/commit/0808f3f8223ca559b42f6ec3b3aab6db41ee00dc))
* **client:** mark some request bodies as optional ([4ee0ba9](https://github.com/RetellAI/retell-python-sdk/commit/4ee0ba9ed6438cf540c6280372eeefdadba91003))


### Chores

* **internal:** fix devcontainers setup ([#298](https://github.com/RetellAI/retell-python-sdk/issues/298)) ([fcd1458](https://github.com/RetellAI/retell-python-sdk/commit/fcd1458c82a7e383047c192f88ddd5b08473ecfd))
* **internal:** properly set __pydantic_private__ ([#301](https://github.com/RetellAI/retell-python-sdk/issues/301)) ([c1114f7](https://github.com/RetellAI/retell-python-sdk/commit/c1114f790b05ad25b773422af221235f8905c48f))
* **internal:** update client tests ([#292](https://github.com/RetellAI/retell-python-sdk/issues/292)) ([224b6c1](https://github.com/RetellAI/retell-python-sdk/commit/224b6c1d6ffdd2b4698d5f3559d438627b654a1d))

## 4.19.0 (2025-02-08)

Full Changelog: [v4.18.0...v4.19.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.18.0...v4.19.0)

### Features

* **api:** api update ([#280](https://github.com/RetellAI/retell-python-sdk/issues/280)) ([9af405b](https://github.com/RetellAI/retell-python-sdk/commit/9af405bae125682ec4d9b6c83f0b533b86d3be14))
* **api:** api update ([#287](https://github.com/RetellAI/retell-python-sdk/issues/287)) ([39dd1c9](https://github.com/RetellAI/retell-python-sdk/commit/39dd1c958a927da6f957b39f0a6e66694760ae8a))
* **api:** api update ([#288](https://github.com/RetellAI/retell-python-sdk/issues/288)) ([3d9779e](https://github.com/RetellAI/retell-python-sdk/commit/3d9779e32935fe0976e05a4709402b68624932c0))
* **client:** send `X-Stainless-Read-Timeout` header ([#284](https://github.com/RetellAI/retell-python-sdk/issues/284)) ([2b6a263](https://github.com/RetellAI/retell-python-sdk/commit/2b6a2633ec85ab1a65086c3947cfdce4076ed0c4))


### Chores

* **internal:** bummp ruff dependency ([#283](https://github.com/RetellAI/retell-python-sdk/issues/283)) ([e58baa1](https://github.com/RetellAI/retell-python-sdk/commit/e58baa15ac174781f82246fc9d2df66294521142))
* **internal:** change default timeout to an int ([#282](https://github.com/RetellAI/retell-python-sdk/issues/282)) ([fe3fd76](https://github.com/RetellAI/retell-python-sdk/commit/fe3fd7658cec53d7d5fa33d1bebe34baa1d266bb))
* **internal:** fix type traversing dictionary params ([#285](https://github.com/RetellAI/retell-python-sdk/issues/285)) ([4587e0f](https://github.com/RetellAI/retell-python-sdk/commit/4587e0f9a77b7da61bbed093cd82e3e25ce93c7f))
* **internal:** minor type handling changes ([#286](https://github.com/RetellAI/retell-python-sdk/issues/286)) ([3ce63ee](https://github.com/RetellAI/retell-python-sdk/commit/3ce63ee23d4aa8e1b11d46ef78108906989b1e2d))

## 4.18.0 (2025-01-31)

Full Changelog: [v4.17.0...v4.18.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.17.0...v4.18.0)

### Features

* **api:** api update ([#276](https://github.com/RetellAI/retell-python-sdk/issues/276)) ([7ed86bd](https://github.com/RetellAI/retell-python-sdk/commit/7ed86bd67409d76ee59f03f00c9411a223577c78))
* **api:** api update ([#278](https://github.com/RetellAI/retell-python-sdk/issues/278)) ([4989317](https://github.com/RetellAI/retell-python-sdk/commit/4989317585e2740b4fdf1d6db2e484167d775ef1))

## 4.17.0 (2025-01-31)

Full Changelog: [v4.16.0...v4.17.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.16.0...v4.17.0)

### Features

* **api:** api update ([#273](https://github.com/RetellAI/retell-python-sdk/issues/273)) ([f5d746a](https://github.com/RetellAI/retell-python-sdk/commit/f5d746a045c044f9be766e0a40ea9033e57dea15))

## 4.16.0 (2025-01-30)

Full Changelog: [v4.15.0...v4.16.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.15.0...v4.16.0)

### Features

* **api:** api update ([#271](https://github.com/RetellAI/retell-python-sdk/issues/271)) ([86eac09](https://github.com/RetellAI/retell-python-sdk/commit/86eac09e39ab947220dd5578701bf2868b570b2e))

## 4.15.0 (2025-01-28)

Full Changelog: [v4.14.0...v4.15.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.14.0...v4.15.0)

### Features

* **api:** api update ([#269](https://github.com/RetellAI/retell-python-sdk/issues/269)) ([e13e666](https://github.com/RetellAI/retell-python-sdk/commit/e13e666c05de6f80e585df43732063792def8074))

## 4.14.0 (2025-01-28)

Full Changelog: [v4.13.0...v4.14.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.13.0...v4.14.0)

### Features

* **api:** api update ([#245](https://github.com/RetellAI/retell-python-sdk/issues/245)) ([01a54af](https://github.com/RetellAI/retell-python-sdk/commit/01a54afff2ed968cbb0b109178bede4a8093412d))
* **api:** api update ([#247](https://github.com/RetellAI/retell-python-sdk/issues/247)) ([0673b40](https://github.com/RetellAI/retell-python-sdk/commit/0673b40f66b9df190b47fa7714b199a5b122d898))
* **api:** api update ([#263](https://github.com/RetellAI/retell-python-sdk/issues/263)) ([79e02a9](https://github.com/RetellAI/retell-python-sdk/commit/79e02a9fc305847ca9e47e848ecc1047fd767ada))
* **api:** api update ([#267](https://github.com/RetellAI/retell-python-sdk/issues/267)) ([11e9c6f](https://github.com/RetellAI/retell-python-sdk/commit/11e9c6f5b6a19e15eff75c91c619bd47998c751c))


### Bug Fixes

* **client:** only call .close() when needed ([#250](https://github.com/RetellAI/retell-python-sdk/issues/250)) ([38e6d83](https://github.com/RetellAI/retell-python-sdk/commit/38e6d83550c4a3270f62518b0fb18b49b381d25c))
* **tests:** make test_get_platform less flaky ([#259](https://github.com/RetellAI/retell-python-sdk/issues/259)) ([3a75282](https://github.com/RetellAI/retell-python-sdk/commit/3a752824957694b07bba425fc82dfc7b503af087))


### Chores

* add missing isclass check ([#248](https://github.com/RetellAI/retell-python-sdk/issues/248)) ([d1f7ac3](https://github.com/RetellAI/retell-python-sdk/commit/d1f7ac32715f4265633e838191e61df1bcc2b882))
* **internal:** avoid pytest-asyncio deprecation warning ([#260](https://github.com/RetellAI/retell-python-sdk/issues/260)) ([a008d31](https://github.com/RetellAI/retell-python-sdk/commit/a008d31a0353c714bde979376e5037c3ea9931b1))
* **internal:** bump httpx dependency ([#249](https://github.com/RetellAI/retell-python-sdk/issues/249)) ([151acda](https://github.com/RetellAI/retell-python-sdk/commit/151acdabd3e0127c287944a906dba3fb3c886360))
* **internal:** bump pyright dependency ([#257](https://github.com/RetellAI/retell-python-sdk/issues/257)) ([f3048bf](https://github.com/RetellAI/retell-python-sdk/commit/f3048bf92d4f2df4540e127e44a0b1654b4eb7bd))
* **internal:** codegen related update ([#252](https://github.com/RetellAI/retell-python-sdk/issues/252)) ([d97ae08](https://github.com/RetellAI/retell-python-sdk/commit/d97ae084de317762b3abb5273b3f5cc286c56581))
* **internal:** codegen related update ([#253](https://github.com/RetellAI/retell-python-sdk/issues/253)) ([79d3d24](https://github.com/RetellAI/retell-python-sdk/commit/79d3d24e9d6d52a490446a7a0f35b2254cae49d1))
* **internal:** minor formatting changes ([#264](https://github.com/RetellAI/retell-python-sdk/issues/264)) ([97edfb9](https://github.com/RetellAI/retell-python-sdk/commit/97edfb99f798973281e2976c36fe88b9c7c84d0e))
* **internal:** minor style changes ([#262](https://github.com/RetellAI/retell-python-sdk/issues/262)) ([fa735b9](https://github.com/RetellAI/retell-python-sdk/commit/fa735b988e07802c934b6e0a03c00e25ce7814c6))
* **internal:** update deps ([#256](https://github.com/RetellAI/retell-python-sdk/issues/256)) ([c4b0f99](https://github.com/RetellAI/retell-python-sdk/commit/c4b0f992526679566559fbe1244889679c862743))


### Documentation

* fix typos ([#251](https://github.com/RetellAI/retell-python-sdk/issues/251)) ([e9c450e](https://github.com/RetellAI/retell-python-sdk/commit/e9c450e2da0d05710b73f350fda269189da8c6bc))
* **raw responses:** fix duplicate `the` ([#258](https://github.com/RetellAI/retell-python-sdk/issues/258)) ([080306f](https://github.com/RetellAI/retell-python-sdk/commit/080306f9c9bf97b834bc9e67593e645c4c90e484))

## 4.13.0 (2025-01-03)

Full Changelog: [v4.12.0...v4.13.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.12.0...v4.13.0)

### Features

* **api:** api update ([#244](https://github.com/RetellAI/retell-python-sdk/issues/244)) ([0dd2989](https://github.com/RetellAI/retell-python-sdk/commit/0dd2989f7f407d52120b36a52acbff44c4bf56e1))


### Chores

* **internal:** codegen related update ([#242](https://github.com/RetellAI/retell-python-sdk/issues/242)) ([41122d6](https://github.com/RetellAI/retell-python-sdk/commit/41122d6051a8f8ac84bfb67a9a309bc820914d2d))

## 4.12.0 (2024-12-27)

Full Changelog: [v4.11.1...v4.12.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.11.1...v4.12.0)

### Features

* **api:** api update ([#238](https://github.com/RetellAI/retell-python-sdk/issues/238)) ([0d12871](https://github.com/RetellAI/retell-python-sdk/commit/0d128717359dae474f8a18ec25d4dd03e964daa5))
* **api:** api update ([#239](https://github.com/RetellAI/retell-python-sdk/issues/239)) ([80ac9de](https://github.com/RetellAI/retell-python-sdk/commit/80ac9dedf50e3f70f891acdc260989df160f5a8d))
* **api:** api update ([#240](https://github.com/RetellAI/retell-python-sdk/issues/240)) ([5a3b444](https://github.com/RetellAI/retell-python-sdk/commit/5a3b444acc9871abf8d3dcd7be0c745c9bee8a2f))
* remove uesless test ([01a09b7](https://github.com/RetellAI/retell-python-sdk/commit/01a09b7a5372c6ae732e491641ca16c028567eaa))


### Chores

* **internal:** add support for TypeAliasType ([#234](https://github.com/RetellAI/retell-python-sdk/issues/234)) ([6b28299](https://github.com/RetellAI/retell-python-sdk/commit/6b2829901b2883d07d4f58c4c83a8f5972d7576b))
* **internal:** bump pyright ([#232](https://github.com/RetellAI/retell-python-sdk/issues/232)) ([dc804e8](https://github.com/RetellAI/retell-python-sdk/commit/dc804e8d8953caedb89d6f781f53e0fa11344c64))
* **internal:** fix some typos ([#237](https://github.com/RetellAI/retell-python-sdk/issues/237)) ([e46e933](https://github.com/RetellAI/retell-python-sdk/commit/e46e933a5051cfdd6e3914a936a6105b42d62a90))
* **internal:** updated imports ([#235](https://github.com/RetellAI/retell-python-sdk/issues/235)) ([2713fb1](https://github.com/RetellAI/retell-python-sdk/commit/2713fb1ab4a2b72c4777fdb384eef0109bbcd4e6))


### Documentation

* **readme:** example snippet for client context manager ([#236](https://github.com/RetellAI/retell-python-sdk/issues/236)) ([95b8f34](https://github.com/RetellAI/retell-python-sdk/commit/95b8f3445b1802ab294c7b3df2549fae1953b6af))

## 4.11.1 (2024-12-09)

Full Changelog: [v4.11.0...v4.11.1](https://github.com/RetellAI/retell-python-sdk/compare/v4.11.0...v4.11.1)

### Chores

* **internal:** bump pydantic dependency ([#227](https://github.com/RetellAI/retell-python-sdk/issues/227)) ([0ddec04](https://github.com/RetellAI/retell-python-sdk/commit/0ddec044da39420f9b43549841db8c5fca8eda97))
* make the `Omit` type public ([#225](https://github.com/RetellAI/retell-python-sdk/issues/225)) ([ac96de0](https://github.com/RetellAI/retell-python-sdk/commit/ac96de09bc9d65a0f3435953dbede0740ad17e63))


### Documentation

* **readme:** fix http client proxies example ([#229](https://github.com/RetellAI/retell-python-sdk/issues/229)) ([0b59722](https://github.com/RetellAI/retell-python-sdk/commit/0b59722f7e65e1f78f43d888f036eede41d0b68f))

## 4.11.0 (2024-12-03)

Full Changelog: [v4.10.0...v4.11.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.10.0...v4.11.0)

### Features

* Fix httpx dependencies ([4730cd9](https://github.com/RetellAI/retell-python-sdk/commit/4730cd9f770f46a86ebfab72da1bc1625babfbf8))
* fix: knowledge base api boolean ([8c06ce9](https://github.com/RetellAI/retell-python-sdk/commit/8c06ce9a9deaa9806d6086dcfb6047150c9e9b5f))


### Bug Fixes

* add missing cryptography dependency ([be4cbd9](https://github.com/RetellAI/retell-python-sdk/commit/be4cbd9727a3dac055139bd39a5668e98a8cf3df))
* knowledge base api boolean ([436c09d](https://github.com/RetellAI/retell-python-sdk/commit/436c09d8c5421654d5f1e28c00353210524e954d))
* serialization logic for multipartform for non-string keys ([489a198](https://github.com/RetellAI/retell-python-sdk/commit/489a198b6af5bc763d687c9b9acbb7e1ca4f758b))


### Chores

* bump ([806aae6](https://github.com/RetellAI/retell-python-sdk/commit/806aae6700a28dada4c569561e88b92aeea7cd28))
* fix formatting ([cf1a618](https://github.com/RetellAI/retell-python-sdk/commit/cf1a6189861640f87debf6aed738aef2ade76f46))
* **internal:** bump pyright ([#222](https://github.com/RetellAI/retell-python-sdk/issues/222)) ([d855687](https://github.com/RetellAI/retell-python-sdk/commit/d855687de9e0c1a688a14bd4692fb31ad869e4c8))
* **tests:** update multipart test values ([1943d93](https://github.com/RetellAI/retell-python-sdk/commit/1943d93617fee96b0de17de72d67d40a170349de))
* warn if serializing a non-string key ([b23ccc0](https://github.com/RetellAI/retell-python-sdk/commit/b23ccc0cce5b154d7a46467932445231e61ae194))

## 4.10.0 (2024-11-29)

Full Changelog: [v4.9.0...v4.10.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.9.0...v4.10.0)

### Features

* **api:** api update ([#217](https://github.com/RetellAI/retell-python-sdk/issues/217)) ([282956d](https://github.com/RetellAI/retell-python-sdk/commit/282956d1aac75aeec7587aaa763d9967b0b3edc3))
* **api:** api update ([#219](https://github.com/RetellAI/retell-python-sdk/issues/219)) ([05ad70e](https://github.com/RetellAI/retell-python-sdk/commit/05ad70eefff255ab68ba14f98b304e5231f4c8f1))
* fix: fix tests ([466239b](https://github.com/RetellAI/retell-python-sdk/commit/466239bd2aabb6f1d7be242b8a580aed748efa34))
* fix: knowledge base api ([1dcf6ee](https://github.com/RetellAI/retell-python-sdk/commit/1dcf6eeb3c1da27928b7318c39aa43039b44fbb4))

## 4.9.0 (2024-11-28)

Full Changelog: [v4.8.0...v4.9.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.8.0...v4.9.0)

### Features

* **api:** api update ([#202](https://github.com/RetellAI/retell-python-sdk/issues/202)) ([8b74190](https://github.com/RetellAI/retell-python-sdk/commit/8b74190c18f22e2e25b926b744905bc3a7e5e369))


### Bug Fixes

* **client:** compat with new httpx 0.28.0 release ([#215](https://github.com/RetellAI/retell-python-sdk/issues/215)) ([962f440](https://github.com/RetellAI/retell-python-sdk/commit/962f4400fd242097cd960c66aaa69f745b42da58))


### Chores

* **internal:** exclude mypy from running on tests ([#212](https://github.com/RetellAI/retell-python-sdk/issues/212)) ([6b8890b](https://github.com/RetellAI/retell-python-sdk/commit/6b8890bcfbad412e9c2e9e3aac9119921f788f85))
* **internal:** fix compat model_dump method when warnings are passed ([#208](https://github.com/RetellAI/retell-python-sdk/issues/208)) ([129bf7f](https://github.com/RetellAI/retell-python-sdk/commit/129bf7f2104b752da5a7c649779d1dc5b8c54402))
* rebuild project due to codegen change ([#204](https://github.com/RetellAI/retell-python-sdk/issues/204)) ([73ef71b](https://github.com/RetellAI/retell-python-sdk/commit/73ef71b0769299dc84091718ea77d7b06bca11a0))
* rebuild project due to codegen change ([#205](https://github.com/RetellAI/retell-python-sdk/issues/205)) ([41aecf5](https://github.com/RetellAI/retell-python-sdk/commit/41aecf5ca2df9da925417d812d0e87b1fb45c63d))
* rebuild project due to codegen change ([#206](https://github.com/RetellAI/retell-python-sdk/issues/206)) ([dc300ff](https://github.com/RetellAI/retell-python-sdk/commit/dc300fff5cd0b3ee1af5018cb7445e7df0ab0746))
* rebuild project due to codegen change ([#207](https://github.com/RetellAI/retell-python-sdk/issues/207)) ([db3cdc0](https://github.com/RetellAI/retell-python-sdk/commit/db3cdc051e04132cc280b12b2f15204eb8b979ab))
* remove now unused `cached-property` dep ([#210](https://github.com/RetellAI/retell-python-sdk/issues/210)) ([e164f74](https://github.com/RetellAI/retell-python-sdk/commit/e164f7463e25aa4a9889cd863cf93db90f20fddc))


### Documentation

* add info log level to readme ([#209](https://github.com/RetellAI/retell-python-sdk/issues/209)) ([8b6e2ef](https://github.com/RetellAI/retell-python-sdk/commit/8b6e2ef6f43fa2232d91ae5ae00bbffb948849ed))

## 4.8.0 (2024-11-03)

Full Changelog: [v4.7.0...v4.8.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.7.0...v4.8.0)

### Features

* **api:** api update ([#199](https://github.com/RetellAI/retell-python-sdk/issues/199)) ([b2069ad](https://github.com/RetellAI/retell-python-sdk/commit/b2069adcaf44e12bb7e3a3bfa780b939abd72497))

## 4.7.0 (2024-10-31)

Full Changelog: [v4.6.0...v4.7.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.6.0...v4.7.0)

### Features

* **api:** api update ([#193](https://github.com/RetellAI/retell-python-sdk/issues/193)) ([46ae92b](https://github.com/RetellAI/retell-python-sdk/commit/46ae92bc17b9d4d9ba193a1d4e91b802f121ec1a))
* **api:** api update ([#194](https://github.com/RetellAI/retell-python-sdk/issues/194)) ([83c4c37](https://github.com/RetellAI/retell-python-sdk/commit/83c4c37100917a0afb7845f24a9ea5b984741026))
* **api:** api update ([#196](https://github.com/RetellAI/retell-python-sdk/issues/196)) ([e897b96](https://github.com/RetellAI/retell-python-sdk/commit/e897b96750faf297c4f4c109ffd49a8fee4c330a))
* **api:** api update ([#197](https://github.com/RetellAI/retell-python-sdk/issues/197)) ([a8a624a](https://github.com/RetellAI/retell-python-sdk/commit/a8a624a783fc47dfcced476c855974d537e6df56))
* **api:** OpenAPI spec update via Stainless API ([#190](https://github.com/RetellAI/retell-python-sdk/issues/190)) ([e98859b](https://github.com/RetellAI/retell-python-sdk/commit/e98859be145a4148664131f6d33c9ea811274a5b))


### Bug Fixes

* **internal:** fix is_basemodel_type ([6af7cf4](https://github.com/RetellAI/retell-python-sdk/commit/6af7cf4792061daa0b8c4c67d6de0b5bbaf0c818))


### Chores

* **internal:** bump pyright / mypy version ([#189](https://github.com/RetellAI/retell-python-sdk/issues/189)) ([29a9814](https://github.com/RetellAI/retell-python-sdk/commit/29a98145c4cf0ceec56c33d95933c4dabf9b3521))
* **internal:** bump ruff ([#188](https://github.com/RetellAI/retell-python-sdk/issues/188)) ([bd939c2](https://github.com/RetellAI/retell-python-sdk/commit/bd939c2475ba709ff65684bb87dd3b56d398e72f))
* **internal:** codegen related update ([#191](https://github.com/RetellAI/retell-python-sdk/issues/191)) ([fbfd28d](https://github.com/RetellAI/retell-python-sdk/commit/fbfd28da765d0c030b8bef0b67fed8db43bdb92e))
* **internal:** codegen related update ([#192](https://github.com/RetellAI/retell-python-sdk/issues/192)) ([ebfc813](https://github.com/RetellAI/retell-python-sdk/commit/ebfc8133ad3b96c963a62fed77736320cbb581b8))


### Documentation

* update CONTRIBUTING.md ([#185](https://github.com/RetellAI/retell-python-sdk/issues/185)) ([a939411](https://github.com/RetellAI/retell-python-sdk/commit/a9394111a918e04b72b1b6e4fdc49ad146172820))

## 4.6.0 (2024-09-17)

Full Changelog: [v4.5.0...v4.6.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.5.0...v4.6.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#183](https://github.com/RetellAI/retell-python-sdk/issues/183)) ([b85bb33](https://github.com/RetellAI/retell-python-sdk/commit/b85bb33bb623f09290e1258b487c3a1ce613549a))

## 4.5.0 (2024-09-10)

Full Changelog: [v4.4.0...v4.5.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.4.0...v4.5.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#176](https://github.com/RetellAI/retell-python-sdk/issues/176)) ([998682e](https://github.com/RetellAI/retell-python-sdk/commit/998682efa7001dd318cb372cf4311cd70a7179d3))


### Chores

* add docstrings to raw response properties ([#180](https://github.com/RetellAI/retell-python-sdk/issues/180)) ([fd726fe](https://github.com/RetellAI/retell-python-sdk/commit/fd726fe37fb0817d81c1c371404dde2148854229))
* pyproject.toml formatting changes ([#178](https://github.com/RetellAI/retell-python-sdk/issues/178)) ([7f18a3c](https://github.com/RetellAI/retell-python-sdk/commit/7f18a3c2ef2ad4585e30e03db6e8074ba19b4a75))

## 4.4.0 (2024-09-04)

Full Changelog: [v4.3.0...v4.4.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.3.0...v4.4.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#173](https://github.com/RetellAI/retell-python-sdk/issues/173)) ([6910a3e](https://github.com/RetellAI/retell-python-sdk/commit/6910a3e17aad00378066e007c5b3566a1384197e))

## 4.3.0 (2024-08-16)

Full Changelog: [v4.2.0...v4.3.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.2.0...v4.3.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#151](https://github.com/RetellAI/retell-python-sdk/issues/151)) ([f562aa4](https://github.com/RetellAI/retell-python-sdk/commit/f562aa4332614db8225d87f5b0089936231f0d8d))
* **api:** OpenAPI spec update via Stainless API ([#160](https://github.com/RetellAI/retell-python-sdk/issues/160)) ([5099f5e](https://github.com/RetellAI/retell-python-sdk/commit/5099f5e179e19633ac30e4ab2ab3a1ea7d730b8e))
* **api:** OpenAPI spec update via Stainless API ([#164](https://github.com/RetellAI/retell-python-sdk/issues/164)) ([c43e921](https://github.com/RetellAI/retell-python-sdk/commit/c43e92118abf709554d8e27a1a5d10c4c3fbd057))
* **api:** OpenAPI spec update via Stainless API ([#167](https://github.com/RetellAI/retell-python-sdk/issues/167)) ([de17f28](https://github.com/RetellAI/retell-python-sdk/commit/de17f28b9b7cdecd9df11f643f8c0b1f3bb25520))
* **api:** OpenAPI spec update via Stainless API ([#168](https://github.com/RetellAI/retell-python-sdk/issues/168)) ([072caf3](https://github.com/RetellAI/retell-python-sdk/commit/072caf3f502734679146a509be73c8632678eea4))
* **client:** add `retry_count` to raw response class ([#155](https://github.com/RetellAI/retell-python-sdk/issues/155)) ([e486f13](https://github.com/RetellAI/retell-python-sdk/commit/e486f1335037ce56a154692edf1f2ad2e21cb8ac))


### Chores

* **ci:** bump prism mock server version ([#162](https://github.com/RetellAI/retell-python-sdk/issues/162)) ([898ad43](https://github.com/RetellAI/retell-python-sdk/commit/898ad43ecb89cb1b0e96b7c64947406d375e73dc))
* **examples:** minor formatting changes ([#166](https://github.com/RetellAI/retell-python-sdk/issues/166)) ([ce9b846](https://github.com/RetellAI/retell-python-sdk/commit/ce9b846eb6f7f0d05df795805d45530eb154f2ac))
* **internal:** bump pyright ([#154](https://github.com/RetellAI/retell-python-sdk/issues/154)) ([372900e](https://github.com/RetellAI/retell-python-sdk/commit/372900ea6bd723c01b2f19d446e1bac29aca0ba9))
* **internal:** bump ruff version ([#157](https://github.com/RetellAI/retell-python-sdk/issues/157)) ([04ebe96](https://github.com/RetellAI/retell-python-sdk/commit/04ebe968e683ef3b5c97195cd4f6ac03348c467e))
* **internal:** codegen related update ([#165](https://github.com/RetellAI/retell-python-sdk/issues/165)) ([940dce4](https://github.com/RetellAI/retell-python-sdk/commit/940dce4aedb77317c3087ffa10e630106110862a))
* **internal:** codegen related update ([#169](https://github.com/RetellAI/retell-python-sdk/issues/169)) ([5f9b799](https://github.com/RetellAI/retell-python-sdk/commit/5f9b799ec5fc1ad0ad1b7fb0cbe08899e8948b70))
* **internal:** ensure package is importable in lint cmd ([#163](https://github.com/RetellAI/retell-python-sdk/issues/163)) ([c94cc06](https://github.com/RetellAI/retell-python-sdk/commit/c94cc068ecb0222f80ffd704232d2f0af8dff085))
* **internal:** remove deprecated ruff config ([#161](https://github.com/RetellAI/retell-python-sdk/issues/161)) ([98cf302](https://github.com/RetellAI/retell-python-sdk/commit/98cf302621370de9b9d47c809aa2697100d63566))
* **internal:** test updates ([#156](https://github.com/RetellAI/retell-python-sdk/issues/156)) ([b69760f](https://github.com/RetellAI/retell-python-sdk/commit/b69760fe8a97c6ca6568fd5050e773f04f6add91))
* **internal:** update pydantic compat helper function ([#158](https://github.com/RetellAI/retell-python-sdk/issues/158)) ([d83e081](https://github.com/RetellAI/retell-python-sdk/commit/d83e081fb5d258881c6c7fa14ed07a1be34cec78))
* **internal:** use `TypeAlias` marker for type assignments ([#153](https://github.com/RetellAI/retell-python-sdk/issues/153)) ([32812a1](https://github.com/RetellAI/retell-python-sdk/commit/32812a121030db9e7ca335c0612ca05f26730b6c))
* **internal:** use different 32bit detection method ([#170](https://github.com/RetellAI/retell-python-sdk/issues/170)) ([e3cdc9c](https://github.com/RetellAI/retell-python-sdk/commit/e3cdc9cff36b9f22b803669baddc7ef467012db2))

## 4.2.0 (2024-08-07)

Full Changelog: [v4.1.0...v4.2.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.1.0...v4.2.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#148](https://github.com/RetellAI/retell-python-sdk/issues/148)) ([f9bfbd3](https://github.com/RetellAI/retell-python-sdk/commit/f9bfbd3b41abd53e59ee116e317d944ea1241b7b))

## 4.1.0 (2024-07-31)

Full Changelog: [v4.0.0...v4.1.0](https://github.com/RetellAI/retell-python-sdk/compare/v4.0.0...v4.1.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#140](https://github.com/RetellAI/retell-python-sdk/issues/140)) ([053c851](https://github.com/RetellAI/retell-python-sdk/commit/053c851ce2054c86260500d6a2dadb7acf010662))
* **api:** OpenAPI spec update via Stainless API ([#146](https://github.com/RetellAI/retell-python-sdk/issues/146)) ([b867c45](https://github.com/RetellAI/retell-python-sdk/commit/b867c45c3943069f062c9746ce3263131ef280e2))


### Chores

* fix error message import example ([#144](https://github.com/RetellAI/retell-python-sdk/issues/144)) ([2efeb89](https://github.com/RetellAI/retell-python-sdk/commit/2efeb8952315d488eff27c669b89acc40ec63b26))
* **internal:** add type construction helper ([#145](https://github.com/RetellAI/retell-python-sdk/issues/145)) ([e9af78c](https://github.com/RetellAI/retell-python-sdk/commit/e9af78c22d646621c1454ced09ec17bce586a5cc))
* **internal:** codegen related update ([#142](https://github.com/RetellAI/retell-python-sdk/issues/142)) ([bde4f77](https://github.com/RetellAI/retell-python-sdk/commit/bde4f77d9af597a59c77c73f559511ed8ed032f8))
* **tests:** update prism version ([#143](https://github.com/RetellAI/retell-python-sdk/issues/143)) ([b7d2019](https://github.com/RetellAI/retell-python-sdk/commit/b7d201954e451dece6d759f88e0a5b5cc59ab39e))

## 4.0.0 (2024-07-08)

Full Changelog: [v3.20.0...v4.0.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.20.0...v4.0.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#137](https://github.com/RetellAI/retell-python-sdk/issues/137)) ([ef87cfa](https://github.com/RetellAI/retell-python-sdk/commit/ef87cfae862e10e943cf6166a8edadb3abaafa60))

## 3.20.0 (2024-07-01)

Full Changelog: [v3.19.0...v3.20.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.19.0...v3.20.0)

### Features

* **api:** manual updates ([#132](https://github.com/RetellAI/retell-python-sdk/issues/132)) ([4cb9aa5](https://github.com/RetellAI/retell-python-sdk/commit/4cb9aa511ae40b89071fed63e0d9597de5541ec2))
* **api:** manual updates ([#134](https://github.com/RetellAI/retell-python-sdk/issues/134)) ([cf92a06](https://github.com/RetellAI/retell-python-sdk/commit/cf92a06417790da71b376eead97335a9c269f745))
* **api:** OpenAPI spec update via Stainless API ([#135](https://github.com/RetellAI/retell-python-sdk/issues/135)) ([c7d47d7](https://github.com/RetellAI/retell-python-sdk/commit/c7d47d76b177b614246fd3aa4fe6cbf31d6b2675))

## 3.19.0 (2024-07-01)

Full Changelog: [v3.18.0...v3.19.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.18.0...v3.19.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#119](https://github.com/RetellAI/retell-python-sdk/issues/119)) ([18c6154](https://github.com/RetellAI/retell-python-sdk/commit/18c61544264369c882bf3c2505bcaa6378148c3e))
* **api:** OpenAPI spec update via Stainless API ([#121](https://github.com/RetellAI/retell-python-sdk/issues/121)) ([ae5868e](https://github.com/RetellAI/retell-python-sdk/commit/ae5868edb0fd3af092027708594e748f235f5189))
* **api:** OpenAPI spec update via Stainless API ([#122](https://github.com/RetellAI/retell-python-sdk/issues/122)) ([22c79c7](https://github.com/RetellAI/retell-python-sdk/commit/22c79c72ab2038d614a75acab6290184efedb978))
* **api:** OpenAPI spec update via Stainless API ([#123](https://github.com/RetellAI/retell-python-sdk/issues/123)) ([b4f187c](https://github.com/RetellAI/retell-python-sdk/commit/b4f187cf5e324b64161052b20a9fdb2e1ca59b48))
* **api:** OpenAPI spec update via Stainless API ([#124](https://github.com/RetellAI/retell-python-sdk/issues/124)) ([577c939](https://github.com/RetellAI/retell-python-sdk/commit/577c939bf49272b170938bf5686aaeafcff7ba5f))
* **api:** OpenAPI spec update via Stainless API ([#125](https://github.com/RetellAI/retell-python-sdk/issues/125)) ([fe98d7e](https://github.com/RetellAI/retell-python-sdk/commit/fe98d7e86c8559266a9add5ea96b64cb12db2ce2))
* **api:** OpenAPI spec update via Stainless API ([#126](https://github.com/RetellAI/retell-python-sdk/issues/126)) ([ccef7fb](https://github.com/RetellAI/retell-python-sdk/commit/ccef7fb7e646ffa0f7bb1e9e53478a068837e5f8))
* **api:** OpenAPI spec update via Stainless API ([#127](https://github.com/RetellAI/retell-python-sdk/issues/127)) ([c4c65b1](https://github.com/RetellAI/retell-python-sdk/commit/c4c65b1f3dc988a2b7f090f3630bb5f114e21c03))
* **api:** OpenAPI spec update via Stainless API ([#128](https://github.com/RetellAI/retell-python-sdk/issues/128)) ([44ba1ed](https://github.com/RetellAI/retell-python-sdk/commit/44ba1ed9a48766bfb511fa3c9e9d272b333df84f))
* **api:** OpenAPI spec update via Stainless API ([#129](https://github.com/RetellAI/retell-python-sdk/issues/129)) ([971b2c7](https://github.com/RetellAI/retell-python-sdk/commit/971b2c7de442dd264b2fcca2bf1ec9d290743351))

## 3.18.0 (2024-06-06)

Full Changelog: [v3.17.0...v3.18.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.17.0...v3.18.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#108](https://github.com/RetellAI/retell-python-sdk/issues/108)) ([73424e3](https://github.com/RetellAI/retell-python-sdk/commit/73424e38af207759d9fe06ba5b8331084fe0383e))
* **api:** OpenAPI spec update via Stainless API ([#110](https://github.com/RetellAI/retell-python-sdk/issues/110)) ([a905225](https://github.com/RetellAI/retell-python-sdk/commit/a9052251dee723affde699de25005ef7938cd5e6))
* **api:** OpenAPI spec update via Stainless API ([#111](https://github.com/RetellAI/retell-python-sdk/issues/111)) ([4243ead](https://github.com/RetellAI/retell-python-sdk/commit/4243ead63925b997a780892b961a5e19b64d80bb))
* **api:** OpenAPI spec update via Stainless API ([#112](https://github.com/RetellAI/retell-python-sdk/issues/112)) ([3ad4a2d](https://github.com/RetellAI/retell-python-sdk/commit/3ad4a2dd30b0d1582c04a2231e7b61fcf01128c3))
* **api:** OpenAPI spec update via Stainless API ([#113](https://github.com/RetellAI/retell-python-sdk/issues/113)) ([d0d0ef2](https://github.com/RetellAI/retell-python-sdk/commit/d0d0ef23ba863e18a6c92c3851a0e8ca2e4c4180))
* **api:** OpenAPI spec update via Stainless API ([#114](https://github.com/RetellAI/retell-python-sdk/issues/114)) ([f479ed8](https://github.com/RetellAI/retell-python-sdk/commit/f479ed89c8c8e98cbbf12dc8fced478b5f79adb2))
* **api:** OpenAPI spec update via Stainless API ([#115](https://github.com/RetellAI/retell-python-sdk/issues/115)) ([f382379](https://github.com/RetellAI/retell-python-sdk/commit/f3823799fd1ac35fb93d0fad5bbd25ac1ba93e43))
* **api:** OpenAPI spec update via Stainless API ([#116](https://github.com/RetellAI/retell-python-sdk/issues/116)) ([38aa122](https://github.com/RetellAI/retell-python-sdk/commit/38aa1222809618eed1c40a0dc1191792b83ddce1))

## 3.17.0 (2024-06-02)

Full Changelog: [v3.16.0...v3.17.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.16.0...v3.17.0)

### Features

* **api:** manual updates ([#106](https://github.com/RetellAI/retell-python-sdk/issues/106)) ([c15069e](https://github.com/RetellAI/retell-python-sdk/commit/c15069e5f73e06e268fb23edfb5d6b03d1766e9e))
* **api:** OpenAPI spec update via Stainless API ([#104](https://github.com/RetellAI/retell-python-sdk/issues/104)) ([49efca0](https://github.com/RetellAI/retell-python-sdk/commit/49efca0a34944ca93221e0ab8c31ef596df93601))

## 3.16.0 (2024-06-02)

Full Changelog: [v3.15.1...v3.16.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.15.1...v3.16.0)

### Features

* **api:** manual updates ([#102](https://github.com/RetellAI/retell-python-sdk/issues/102)) ([07c03db](https://github.com/RetellAI/retell-python-sdk/commit/07c03dbc7e1292750b0b84a2ada5d1528af922d0))
* **api:** manual updates ([#98](https://github.com/RetellAI/retell-python-sdk/issues/98)) ([34efb1a](https://github.com/RetellAI/retell-python-sdk/commit/34efb1a827e36fe1b560db13c47440f3456a66d4))
* **api:** OpenAPI spec update via Stainless API ([#100](https://github.com/RetellAI/retell-python-sdk/issues/100)) ([13e20f5](https://github.com/RetellAI/retell-python-sdk/commit/13e20f5aa61825e6e820be30ad68384d7107a8a8))
* **api:** OpenAPI spec update via Stainless API ([#101](https://github.com/RetellAI/retell-python-sdk/issues/101)) ([713b30a](https://github.com/RetellAI/retell-python-sdk/commit/713b30ade135ab46824101d4bf18a8592142065e))
* **api:** OpenAPI spec update via Stainless API ([#96](https://github.com/RetellAI/retell-python-sdk/issues/96)) ([1863aa2](https://github.com/RetellAI/retell-python-sdk/commit/1863aa236fa9511d0386293fe9aefd4e55624939))
* **api:** OpenAPI spec update via Stainless API ([#99](https://github.com/RetellAI/retell-python-sdk/issues/99)) ([d87ad31](https://github.com/RetellAI/retell-python-sdk/commit/d87ad3136d6c07ca3da7f7e763b288888b20276c))

## 3.15.1 (2024-05-20)

Full Changelog: [v3.15.0...v3.15.1](https://github.com/RetellAI/retell-python-sdk/compare/v3.15.0...v3.15.1)

### Bug Fixes

* **client:** correct formatting of array query params ([7d91e92](https://github.com/RetellAI/retell-python-sdk/commit/7d91e926042f2ecd5b2a9ece933cbc21eca68925))

## 3.15.0 (2024-05-20)

Full Changelog: [v3.14.0...v3.15.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.14.0...v3.15.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#87](https://github.com/RetellAI/retell-python-sdk/issues/87)) ([4869186](https://github.com/RetellAI/retell-python-sdk/commit/4869186ef68f3da1246dc6302ec959f065118a21))
* **api:** OpenAPI spec update via Stainless API ([#89](https://github.com/RetellAI/retell-python-sdk/issues/89)) ([49bd112](https://github.com/RetellAI/retell-python-sdk/commit/49bd1129cc05f6c6c113b933510d597038cc8ceb))


### Bug Fixes

* **client:** correct array format for query strings ([069cc04](https://github.com/RetellAI/retell-python-sdk/commit/069cc047958ba69cb5afac7a6dd197391b3801bd))

## 3.14.0 (2024-05-12)

Full Changelog: [v3.13.0...v3.14.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.13.0...v3.14.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#85](https://github.com/RetellAI/retell-python-sdk/issues/85)) ([28607e1](https://github.com/RetellAI/retell-python-sdk/commit/28607e18888f886c903deb369504def85d9e6926))

## 3.13.0 (2024-05-11)

Full Changelog: [v3.12.0...v3.13.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.12.0...v3.13.0)

### Features

* **api:** manual updates ([#83](https://github.com/RetellAI/retell-python-sdk/issues/83)) ([aafa41c](https://github.com/RetellAI/retell-python-sdk/commit/aafa41cdeabd0104945c64ff5026df2b1e7b86eb))
* **api:** manual updates ([#84](https://github.com/RetellAI/retell-python-sdk/issues/84)) ([e101c16](https://github.com/RetellAI/retell-python-sdk/commit/e101c169c7ff84e7dd1b650955854087c69763f8))
* **api:** OpenAPI spec update via Stainless API ([#79](https://github.com/RetellAI/retell-python-sdk/issues/79)) ([d5b8b30](https://github.com/RetellAI/retell-python-sdk/commit/d5b8b30f2eee346a9ce9c55af7498ca15f621add))
* **api:** OpenAPI spec update via Stainless API ([#81](https://github.com/RetellAI/retell-python-sdk/issues/81)) ([9d14e1d](https://github.com/RetellAI/retell-python-sdk/commit/9d14e1d127d649f010bcd14d9b6e49c70ae281a2))
* **api:** OpenAPI spec update via Stainless API ([#82](https://github.com/RetellAI/retell-python-sdk/issues/82)) ([6ec9a3e](https://github.com/RetellAI/retell-python-sdk/commit/6ec9a3e6d359497f7fd5094a7c3b41f4ca702ce2))

## 3.12.0 (2024-05-01)

Full Changelog: [v3.11.0...v3.12.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.11.0...v3.12.0)

### Features

* **api:** manual updates ([#78](https://github.com/RetellAI/retell-python-sdk/issues/78)) ([26071b4](https://github.com/RetellAI/retell-python-sdk/commit/26071b46c249b322659f1286f1fb1047b87cdda7))
* **api:** OpenAPI spec update via Stainless API ([#75](https://github.com/RetellAI/retell-python-sdk/issues/75)) ([379b4a5](https://github.com/RetellAI/retell-python-sdk/commit/379b4a515eba88e4ddaa6206fd99f0756b18998c))
* **api:** OpenAPI spec update via Stainless API ([#77](https://github.com/RetellAI/retell-python-sdk/issues/77)) ([c3be675](https://github.com/RetellAI/retell-python-sdk/commit/c3be675ec32b1d242928ad28ccef91e72a1e9cc2))

## 3.11.0 (2024-04-26)

Full Changelog: [v3.10.0...v3.11.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.10.0...v3.11.0)

### Features

* add package" ([45b5c3d](https://github.com/RetellAI/retell-python-sdk/commit/45b5c3d2d9ae9a78a5ae8b36b2d306551738176a))
* compile errors ([8a885a2](https://github.com/RetellAI/retell-python-sdk/commit/8a885a231b24cb01a170a9ed3f69ebbdde496459))
* webhook security ([b5fa4bd](https://github.com/RetellAI/retell-python-sdk/commit/b5fa4bdf9d9bc76b80394de405f1925ba1d8113d))

## 3.10.0 (2024-04-26)

Full Changelog: [v3.9.0...v3.10.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.9.0...v3.10.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#69](https://github.com/RetellAI/retell-python-sdk/issues/69)) ([5359b55](https://github.com/RetellAI/retell-python-sdk/commit/5359b55ec7daa7e2987b04358b70c0cb6e639868))
* **api:** OpenAPI spec update via Stainless API ([#71](https://github.com/RetellAI/retell-python-sdk/issues/71)) ([6dace9c](https://github.com/RetellAI/retell-python-sdk/commit/6dace9cc396322519f2e8dbc18fcb5704460c208))
* **api:** OpenAPI spec update via Stainless API ([#72](https://github.com/RetellAI/retell-python-sdk/issues/72)) ([f0828c0](https://github.com/RetellAI/retell-python-sdk/commit/f0828c044ba21f7cd9f7cb0922325cac5ceab33e))
* **api:** OpenAPI spec update via Stainless API ([#73](https://github.com/RetellAI/retell-python-sdk/issues/73)) ([9b4bd2a](https://github.com/RetellAI/retell-python-sdk/commit/9b4bd2a947e7860df7dc3b998436b2e5c750c715))

## 3.9.0 (2024-04-24)

Full Changelog: [v3.8.0...v3.9.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.8.0...v3.9.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#62](https://github.com/RetellAI/retell-python-sdk/issues/62)) ([395ddfc](https://github.com/RetellAI/retell-python-sdk/commit/395ddfc134e881821495bc653d7c23946f5f9f08))
* **api:** OpenAPI spec update via Stainless API ([#63](https://github.com/RetellAI/retell-python-sdk/issues/63)) ([64cdc71](https://github.com/RetellAI/retell-python-sdk/commit/64cdc71301bd82f3df157db82ac1ccb9b6420fd4))
* **api:** update via SDK Studio ([#59](https://github.com/RetellAI/retell-python-sdk/issues/59)) ([a78e8c2](https://github.com/RetellAI/retell-python-sdk/commit/a78e8c246d5a8a76689707a54677dd8052047083))
* **api:** update via SDK Studio ([#61](https://github.com/RetellAI/retell-python-sdk/issues/61)) ([8d97e8d](https://github.com/RetellAI/retell-python-sdk/commit/8d97e8def8c3efb45e308fe955214e19d9d07188))
* **api:** update via SDK Studio ([#64](https://github.com/RetellAI/retell-python-sdk/issues/64)) ([211e974](https://github.com/RetellAI/retell-python-sdk/commit/211e974a22b1d10adc7484e647381c13745765cb))
* **api:** update via SDK Studio ([#65](https://github.com/RetellAI/retell-python-sdk/issues/65)) ([46a5735](https://github.com/RetellAI/retell-python-sdk/commit/46a5735c31d825696efe1da944b7029e6a8fb67f))
* **api:** update via SDK Studio ([#66](https://github.com/RetellAI/retell-python-sdk/issues/66)) ([c9e8760](https://github.com/RetellAI/retell-python-sdk/commit/c9e876011d5a62ead8ea65e492cec457c05aec49))
* **api:** update via SDK Studio ([#67](https://github.com/RetellAI/retell-python-sdk/issues/67)) ([29a4cb1](https://github.com/RetellAI/retell-python-sdk/commit/29a4cb1ee2cea8ab4cc17b74558e3ffa5ae32db4))
* **api:** update via SDK Studio ([#68](https://github.com/RetellAI/retell-python-sdk/issues/68)) ([e66008d](https://github.com/RetellAI/retell-python-sdk/commit/e66008da5eb42308b8c0d97f8f35a41d3731c27d))

## 3.8.0 (2024-04-21)

Full Changelog: [v3.7.0...v3.8.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.7.0...v3.8.0)

### Features

* **api:** update via SDK Studio ([#57](https://github.com/RetellAI/retell-python-sdk/issues/57)) ([a964fb5](https://github.com/RetellAI/retell-python-sdk/commit/a964fb5861ba611c2790a1b38c9967640c6edcbf))

## 3.7.0 (2024-04-20)

Full Changelog: [v3.6.0...v3.7.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.6.0...v3.7.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#55](https://github.com/RetellAI/retell-python-sdk/issues/55)) ([8c034c2](https://github.com/RetellAI/retell-python-sdk/commit/8c034c2246df61369fa9383c04d63d3d7ad9ab8c))

## 3.6.0 (2024-04-16)

Full Changelog: [v3.5.0...v3.6.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.5.0...v3.6.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#51](https://github.com/RetellAI/retell-python-sdk/issues/51)) ([5207437](https://github.com/RetellAI/retell-python-sdk/commit/5207437ef2da2e59c3930526b6a576c5b17ab92b))
* **api:** OpenAPI spec update via Stainless API ([#53](https://github.com/RetellAI/retell-python-sdk/issues/53)) ([41deec0](https://github.com/RetellAI/retell-python-sdk/commit/41deec01753d2db6a4ee4cd93a91c66ef5de8b2f))
* **api:** OpenAPI spec update via Stainless API ([#54](https://github.com/RetellAI/retell-python-sdk/issues/54)) ([1a233db](https://github.com/RetellAI/retell-python-sdk/commit/1a233db002079497e5224db02a328a19f28735d0))

## 3.5.0 (2024-04-09)

Full Changelog: [v3.4.0...v3.5.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.4.0...v3.5.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#40](https://github.com/RetellAI/retell-python-sdk/issues/40)) ([a03bf90](https://github.com/RetellAI/retell-python-sdk/commit/a03bf90f56a00f6eab16cd00e2b4421baf0afcdf))
* **api:** OpenAPI spec update via Stainless API ([#41](https://github.com/RetellAI/retell-python-sdk/issues/41)) ([c2cf74c](https://github.com/RetellAI/retell-python-sdk/commit/c2cf74c755453d0261044ad53b6bbec56ad648f6))
* **api:** OpenAPI spec update via Stainless API ([#43](https://github.com/RetellAI/retell-python-sdk/issues/43)) ([15d48bc](https://github.com/RetellAI/retell-python-sdk/commit/15d48bc7f60f3cd19a260feac4653d00962c0dc3))
* **api:** OpenAPI spec update via Stainless API ([#45](https://github.com/RetellAI/retell-python-sdk/issues/45)) ([5b1dd2e](https://github.com/RetellAI/retell-python-sdk/commit/5b1dd2e5f84e4b9941f09f29e7290e79edc4bc94))
* **api:** OpenAPI spec update via Stainless API ([#47](https://github.com/RetellAI/retell-python-sdk/issues/47)) ([f9de6a2](https://github.com/RetellAI/retell-python-sdk/commit/f9de6a26081ead079bddb0e849ccbe1c3f79713b))
* **api:** OpenAPI spec update via Stainless API ([#48](https://github.com/RetellAI/retell-python-sdk/issues/48)) ([679b14d](https://github.com/RetellAI/retell-python-sdk/commit/679b14de819fdde12c87eac7325620a6de1add39))
* **api:** OpenAPI spec update via Stainless API ([#49](https://github.com/RetellAI/retell-python-sdk/issues/49)) ([f6946bb](https://github.com/RetellAI/retell-python-sdk/commit/f6946bb3ebea62631153e59e9657b26b3a912b35))
* **api:** OpenAPI spec update via Stainless API ([#50](https://github.com/RetellAI/retell-python-sdk/issues/50)) ([bb493f3](https://github.com/RetellAI/retell-python-sdk/commit/bb493f3584ffa972bf61e1bc68e5ba27123baf09))
* **api:** update via SDK Studio ([#38](https://github.com/RetellAI/retell-python-sdk/issues/38)) ([ae81995](https://github.com/RetellAI/retell-python-sdk/commit/ae81995d2e60df916798bb5912165b231206b03b))
* **api:** update via SDK Studio ([#42](https://github.com/RetellAI/retell-python-sdk/issues/42)) ([edbc78a](https://github.com/RetellAI/retell-python-sdk/commit/edbc78a33640b823010d5fd7e8e252d98207a00e))
* **api:** update via SDK Studio ([#44](https://github.com/RetellAI/retell-python-sdk/issues/44)) ([4ae3374](https://github.com/RetellAI/retell-python-sdk/commit/4ae337497e4c6fed1799aa69819d57a63d59e63a))
* **api:** update via SDK Studio ([#46](https://github.com/RetellAI/retell-python-sdk/issues/46)) ([7e9f13d](https://github.com/RetellAI/retell-python-sdk/commit/7e9f13d5e0b1e621fb809d5607450294951fdd39))

## 3.4.0 (2024-04-05)

Full Changelog: [v3.3.0...v3.4.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.3.0...v3.4.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#33](https://github.com/RetellAI/retell-python-sdk/issues/33)) ([e66b794](https://github.com/RetellAI/retell-python-sdk/commit/e66b79435d1375db65e1d5d5fe35d184b6bcb3b1))
* **api:** OpenAPI spec update via Stainless API ([#36](https://github.com/RetellAI/retell-python-sdk/issues/36)) ([6a640a4](https://github.com/RetellAI/retell-python-sdk/commit/6a640a4ced26ee672d5b4e649a500ea673efaa0b))
* **api:** OpenAPI spec update via Stainless API ([#37](https://github.com/RetellAI/retell-python-sdk/issues/37)) ([05fa284](https://github.com/RetellAI/retell-python-sdk/commit/05fa284ef46fc2d6c1970ace5e40a0e4079fc205))

## 3.3.0 (2024-03-29)

Full Changelog: [v3.2.0...v3.3.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.2.0...v3.3.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#31](https://github.com/RetellAI/retell-python-sdk/issues/31)) ([5b83e03](https://github.com/RetellAI/retell-python-sdk/commit/5b83e0331d1a75aa7bbcb92181c9012a9cb688af))

## 3.2.0 (2024-03-28)

Full Changelog: [v3.1.0...v3.2.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.1.0...v3.2.0)

### Features

* **api:** OpenAPI spec update via Stainless API ([#28](https://github.com/RetellAI/retell-python-sdk/issues/28)) ([7854389](https://github.com/RetellAI/retell-python-sdk/commit/7854389a3f89c8e25b6f4380b192f7a9d79b8e6d))
* **api:** OpenAPI spec update via Stainless API ([#30](https://github.com/RetellAI/retell-python-sdk/issues/30)) ([c35135a](https://github.com/RetellAI/retell-python-sdk/commit/c35135ac8a055afc5871567e0028bbdeefb55ad6))

## 3.1.0 (2024-03-27)

Full Changelog: [v3.0.0...v3.1.0](https://github.com/RetellAI/retell-python-sdk/compare/v3.0.0...v3.1.0)

### Features

* **api:** update via SDK Studio ([#26](https://github.com/RetellAI/retell-python-sdk/issues/26)) ([0130013](https://github.com/RetellAI/retell-python-sdk/commit/0130013d9360370b2a83ffdbb142185e26944ddd))

## 3.0.0 (2024-03-26)

Full Changelog: [v0.1.0-alpha.5...v3.0.0](https://github.com/RetellAI/retell-python-sdk/compare/v0.1.0-alpha.5...v3.0.0)

### Features

* **api:** update via SDK Studio ([37356d8](https://github.com/RetellAI/retell-python-sdk/commit/37356d8b0e0ba809e6fc7128daaac517679fb16a))
* **api:** update via SDK Studio ([8f03138](https://github.com/RetellAI/retell-python-sdk/commit/8f031387fedc79545b80ef01c12a581a7efe8f14))
* **api:** update via SDK Studio ([3ef0339](https://github.com/RetellAI/retell-python-sdk/commit/3ef03393744c78be167a4b7f20ae718bfc57a7be))
* **api:** update via SDK Studio ([c9aac94](https://github.com/RetellAI/retell-python-sdk/commit/c9aac942c63a18f2fb59b90fba665e09a841e800))
* **api:** update via SDK Studio ([290cb85](https://github.com/RetellAI/retell-python-sdk/commit/290cb852ef13a5e7dd88ef5d239c94f73b098ffa))
* **api:** update via SDK Studio ([b8221ed](https://github.com/RetellAI/retell-python-sdk/commit/b8221ede7d97a11b731ab34632861547c2eba98c))
* **api:** update via SDK Studio ([054b303](https://github.com/RetellAI/retell-python-sdk/commit/054b3037a6e47a3eec992a59e21ddae14c38b8f2))
* **api:** update via SDK Studio ([7141964](https://github.com/RetellAI/retell-python-sdk/commit/7141964d7ca6562d49bd75432c3f1d62d2e22194))
* **api:** update via SDK Studio ([07021ed](https://github.com/RetellAI/retell-python-sdk/commit/07021ed4290343ccae0093caaaece849b9622f22))
* **api:** update via SDK Studio ([bc8943b](https://github.com/RetellAI/retell-python-sdk/commit/bc8943b8f376f7c1ad90b9c68cf3238734f65136))
* **api:** update via SDK Studio ([085a1c6](https://github.com/RetellAI/retell-python-sdk/commit/085a1c6b4566596f9db1acb95c8a84d0b942f5e2))
* **api:** update via SDK Studio ([0d714d7](https://github.com/RetellAI/retell-python-sdk/commit/0d714d7504df675161eded3c95d6c7189bbd3f61))
* **api:** update via SDK Studio ([047ff47](https://github.com/RetellAI/retell-python-sdk/commit/047ff47aeca6cc1cb43e999ad94b9946c8d35514))
* **api:** update via SDK Studio ([8a3c23e](https://github.com/RetellAI/retell-python-sdk/commit/8a3c23e49948709c2b405a25533e047d69adbd98))
* **api:** update via SDK Studio ([5b35eca](https://github.com/RetellAI/retell-python-sdk/commit/5b35eca9b34b41684ab8700c21c3a9c2ecc4b070))
* **api:** update via SDK Studio ([5505d55](https://github.com/RetellAI/retell-python-sdk/commit/5505d553fd7a2270cb0ef974d9eeec42af2328b0))
* **api:** update via SDK Studio ([d6440a0](https://github.com/RetellAI/retell-python-sdk/commit/d6440a06c853e65ca51e422320e9a952a21380ba))
* **api:** update via SDK Studio ([cae2bfd](https://github.com/RetellAI/retell-python-sdk/commit/cae2bfdec3298973d0430c03c93252f6b3acac90))
* **api:** update via SDK Studio ([bbb8b5b](https://github.com/RetellAI/retell-python-sdk/commit/bbb8b5bc4b6fd329a408c9a9550650946627abb2))
* **api:** update via SDK Studio ([5f99a59](https://github.com/RetellAI/retell-python-sdk/commit/5f99a59a97604b6c3f59e0032979efd206d402ce))
* **api:** update via SDK Studio ([e0b7fe3](https://github.com/RetellAI/retell-python-sdk/commit/e0b7fe38077c86e86766d219c2b12f036a3bff4d))
* **api:** update via SDK Studio ([#4](https://github.com/RetellAI/retell-python-sdk/issues/4)) ([470446d](https://github.com/RetellAI/retell-python-sdk/commit/470446dabd1e8a3f371d817debcce760c7566aca))
* **api:** update via SDK Studio ([#6](https://github.com/RetellAI/retell-python-sdk/issues/6)) ([d0018ba](https://github.com/RetellAI/retell-python-sdk/commit/d0018ba83f53b5f9ba729287eb1e7417705c94f9))
* **api:** update via SDK Studio ([#8](https://github.com/RetellAI/retell-python-sdk/issues/8)) ([073a0ff](https://github.com/RetellAI/retell-python-sdk/commit/073a0ff186f381023818aade9d2ec909a93d4137))
* **api:** update via SDK Studio ([#9](https://github.com/RetellAI/retell-python-sdk/issues/9)) ([ed6dfba](https://github.com/RetellAI/retell-python-sdk/commit/ed6dfbac3ddf20c1ee8a9ff78ab6e23df1be1a85))
* OpenAPI spec update ([6dbed1a](https://github.com/RetellAI/retell-python-sdk/commit/6dbed1a8a382913ed6d81ab52dbbec37019a4cde))


### Chores

* go live ([#2](https://github.com/RetellAI/retell-python-sdk/issues/2)) ([a7ea29d](https://github.com/RetellAI/retell-python-sdk/commit/a7ea29d9d2c2680bed319eed192094f22f1265ad))

## 0.1.0-alpha.5 (2024-03-26)

Full Changelog: [v0.1.0-alpha.4...v0.1.0-alpha.5](https://github.com/RetellAI/retell-python-sdk/compare/v0.1.0-alpha.4...v0.1.0-alpha.5)

### Features

* **api:** update via SDK Studio ([37356d8](https://github.com/RetellAI/retell-python-sdk/commit/37356d8b0e0ba809e6fc7128daaac517679fb16a))
* **api:** update via SDK Studio ([8f03138](https://github.com/RetellAI/retell-python-sdk/commit/8f031387fedc79545b80ef01c12a581a7efe8f14))
* **api:** update via SDK Studio ([3ef0339](https://github.com/RetellAI/retell-python-sdk/commit/3ef03393744c78be167a4b7f20ae718bfc57a7be))
* **api:** update via SDK Studio ([c9aac94](https://github.com/RetellAI/retell-python-sdk/commit/c9aac942c63a18f2fb59b90fba665e09a841e800))
* **api:** update via SDK Studio ([290cb85](https://github.com/RetellAI/retell-python-sdk/commit/290cb852ef13a5e7dd88ef5d239c94f73b098ffa))
* **api:** update via SDK Studio ([b8221ed](https://github.com/RetellAI/retell-python-sdk/commit/b8221ede7d97a11b731ab34632861547c2eba98c))
* **api:** update via SDK Studio ([054b303](https://github.com/RetellAI/retell-python-sdk/commit/054b3037a6e47a3eec992a59e21ddae14c38b8f2))
* **api:** update via SDK Studio ([7141964](https://github.com/RetellAI/retell-python-sdk/commit/7141964d7ca6562d49bd75432c3f1d62d2e22194))
* **api:** update via SDK Studio ([07021ed](https://github.com/RetellAI/retell-python-sdk/commit/07021ed4290343ccae0093caaaece849b9622f22))
* **api:** update via SDK Studio ([bc8943b](https://github.com/RetellAI/retell-python-sdk/commit/bc8943b8f376f7c1ad90b9c68cf3238734f65136))
* **api:** update via SDK Studio ([085a1c6](https://github.com/RetellAI/retell-python-sdk/commit/085a1c6b4566596f9db1acb95c8a84d0b942f5e2))
* **api:** update via SDK Studio ([0d714d7](https://github.com/RetellAI/retell-python-sdk/commit/0d714d7504df675161eded3c95d6c7189bbd3f61))
* **api:** update via SDK Studio ([047ff47](https://github.com/RetellAI/retell-python-sdk/commit/047ff47aeca6cc1cb43e999ad94b9946c8d35514))
* **api:** update via SDK Studio ([8a3c23e](https://github.com/RetellAI/retell-python-sdk/commit/8a3c23e49948709c2b405a25533e047d69adbd98))
* **api:** update via SDK Studio ([5b35eca](https://github.com/RetellAI/retell-python-sdk/commit/5b35eca9b34b41684ab8700c21c3a9c2ecc4b070))
* **api:** update via SDK Studio ([5505d55](https://github.com/RetellAI/retell-python-sdk/commit/5505d553fd7a2270cb0ef974d9eeec42af2328b0))
* **api:** update via SDK Studio ([d6440a0](https://github.com/RetellAI/retell-python-sdk/commit/d6440a06c853e65ca51e422320e9a952a21380ba))
* **api:** update via SDK Studio ([cae2bfd](https://github.com/RetellAI/retell-python-sdk/commit/cae2bfdec3298973d0430c03c93252f6b3acac90))
* **api:** update via SDK Studio ([bbb8b5b](https://github.com/RetellAI/retell-python-sdk/commit/bbb8b5bc4b6fd329a408c9a9550650946627abb2))
* **api:** update via SDK Studio ([5f99a59](https://github.com/RetellAI/retell-python-sdk/commit/5f99a59a97604b6c3f59e0032979efd206d402ce))
* **api:** update via SDK Studio ([e0b7fe3](https://github.com/RetellAI/retell-python-sdk/commit/e0b7fe38077c86e86766d219c2b12f036a3bff4d))
* **api:** update via SDK Studio ([#4](https://github.com/RetellAI/retell-python-sdk/issues/4)) ([470446d](https://github.com/RetellAI/retell-python-sdk/commit/470446dabd1e8a3f371d817debcce760c7566aca))
* **api:** update via SDK Studio ([#6](https://github.com/RetellAI/retell-python-sdk/issues/6)) ([d0018ba](https://github.com/RetellAI/retell-python-sdk/commit/d0018ba83f53b5f9ba729287eb1e7417705c94f9))
* **api:** update via SDK Studio ([#8](https://github.com/RetellAI/retell-python-sdk/issues/8)) ([073a0ff](https://github.com/RetellAI/retell-python-sdk/commit/073a0ff186f381023818aade9d2ec909a93d4137))
* **api:** update via SDK Studio ([#9](https://github.com/RetellAI/retell-python-sdk/issues/9)) ([ed6dfba](https://github.com/RetellAI/retell-python-sdk/commit/ed6dfbac3ddf20c1ee8a9ff78ab6e23df1be1a85))
* OpenAPI spec update ([6dbed1a](https://github.com/RetellAI/retell-python-sdk/commit/6dbed1a8a382913ed6d81ab52dbbec37019a4cde))


### Chores

* go live ([#2](https://github.com/RetellAI/retell-python-sdk/issues/2)) ([a7ea29d](https://github.com/RetellAI/retell-python-sdk/commit/a7ea29d9d2c2680bed319eed192094f22f1265ad))

## 0.1.0-alpha.4 (2024-03-26)

Full Changelog: [v0.1.0-alpha.3...v0.1.0-alpha.4](https://github.com/RetellAI/retell-python-sdk/compare/v0.1.0-alpha.3...v0.1.0-alpha.4)

### Features

* **api:** update via SDK Studio ([#9](https://github.com/RetellAI/retell-python-sdk/issues/9)) ([ed6dfba](https://github.com/RetellAI/retell-python-sdk/commit/ed6dfbac3ddf20c1ee8a9ff78ab6e23df1be1a85))

## 0.1.0-alpha.3 (2024-03-26)

Full Changelog: [v0.1.0-alpha.2...v0.1.0-alpha.3](https://github.com/RetellAI/retell-python-sdk/compare/v0.1.0-alpha.2...v0.1.0-alpha.3)

### Features

* **api:** update via SDK Studio ([#6](https://github.com/RetellAI/retell-python-sdk/issues/6)) ([d0018ba](https://github.com/RetellAI/retell-python-sdk/commit/d0018ba83f53b5f9ba729287eb1e7417705c94f9))
* **api:** update via SDK Studio ([#8](https://github.com/RetellAI/retell-python-sdk/issues/8)) ([073a0ff](https://github.com/RetellAI/retell-python-sdk/commit/073a0ff186f381023818aade9d2ec909a93d4137))

## 0.1.0-alpha.2 (2024-03-26)

Full Changelog: [v0.1.0-alpha.1...v0.1.0-alpha.2](https://github.com/RetellAI/retell-python-sdk/compare/v0.1.0-alpha.1...v0.1.0-alpha.2)

### Features

* **api:** update via SDK Studio ([#4](https://github.com/RetellAI/retell-python-sdk/issues/4)) ([470446d](https://github.com/RetellAI/retell-python-sdk/commit/470446dabd1e8a3f371d817debcce760c7566aca))

## 0.1.0-alpha.1 (2024-03-26)

Full Changelog: [v0.0.1-alpha.0...v0.1.0-alpha.1](https://github.com/RetellAI/retell-python-sdk/compare/v0.0.1-alpha.0...v0.1.0-alpha.1)

### Features

* **api:** update via SDK Studio ([37356d8](https://github.com/RetellAI/retell-python-sdk/commit/37356d8b0e0ba809e6fc7128daaac517679fb16a))
* **api:** update via SDK Studio ([8f03138](https://github.com/RetellAI/retell-python-sdk/commit/8f031387fedc79545b80ef01c12a581a7efe8f14))
* **api:** update via SDK Studio ([3ef0339](https://github.com/RetellAI/retell-python-sdk/commit/3ef03393744c78be167a4b7f20ae718bfc57a7be))
* **api:** update via SDK Studio ([c9aac94](https://github.com/RetellAI/retell-python-sdk/commit/c9aac942c63a18f2fb59b90fba665e09a841e800))
* **api:** update via SDK Studio ([290cb85](https://github.com/RetellAI/retell-python-sdk/commit/290cb852ef13a5e7dd88ef5d239c94f73b098ffa))
* **api:** update via SDK Studio ([b8221ed](https://github.com/RetellAI/retell-python-sdk/commit/b8221ede7d97a11b731ab34632861547c2eba98c))
* **api:** update via SDK Studio ([054b303](https://github.com/RetellAI/retell-python-sdk/commit/054b3037a6e47a3eec992a59e21ddae14c38b8f2))
* **api:** update via SDK Studio ([7141964](https://github.com/RetellAI/retell-python-sdk/commit/7141964d7ca6562d49bd75432c3f1d62d2e22194))
* **api:** update via SDK Studio ([07021ed](https://github.com/RetellAI/retell-python-sdk/commit/07021ed4290343ccae0093caaaece849b9622f22))
* **api:** update via SDK Studio ([bc8943b](https://github.com/RetellAI/retell-python-sdk/commit/bc8943b8f376f7c1ad90b9c68cf3238734f65136))
* **api:** update via SDK Studio ([085a1c6](https://github.com/RetellAI/retell-python-sdk/commit/085a1c6b4566596f9db1acb95c8a84d0b942f5e2))
* **api:** update via SDK Studio ([0d714d7](https://github.com/RetellAI/retell-python-sdk/commit/0d714d7504df675161eded3c95d6c7189bbd3f61))
* **api:** update via SDK Studio ([047ff47](https://github.com/RetellAI/retell-python-sdk/commit/047ff47aeca6cc1cb43e999ad94b9946c8d35514))
* **api:** update via SDK Studio ([8a3c23e](https://github.com/RetellAI/retell-python-sdk/commit/8a3c23e49948709c2b405a25533e047d69adbd98))
* **api:** update via SDK Studio ([5b35eca](https://github.com/RetellAI/retell-python-sdk/commit/5b35eca9b34b41684ab8700c21c3a9c2ecc4b070))
* **api:** update via SDK Studio ([5505d55](https://github.com/RetellAI/retell-python-sdk/commit/5505d553fd7a2270cb0ef974d9eeec42af2328b0))
* **api:** update via SDK Studio ([d6440a0](https://github.com/RetellAI/retell-python-sdk/commit/d6440a06c853e65ca51e422320e9a952a21380ba))
* **api:** update via SDK Studio ([cae2bfd](https://github.com/RetellAI/retell-python-sdk/commit/cae2bfdec3298973d0430c03c93252f6b3acac90))
* **api:** update via SDK Studio ([bbb8b5b](https://github.com/RetellAI/retell-python-sdk/commit/bbb8b5bc4b6fd329a408c9a9550650946627abb2))
* **api:** update via SDK Studio ([5f99a59](https://github.com/RetellAI/retell-python-sdk/commit/5f99a59a97604b6c3f59e0032979efd206d402ce))
* **api:** update via SDK Studio ([e0b7fe3](https://github.com/RetellAI/retell-python-sdk/commit/e0b7fe38077c86e86766d219c2b12f036a3bff4d))
* OpenAPI spec update ([6dbed1a](https://github.com/RetellAI/retell-python-sdk/commit/6dbed1a8a382913ed6d81ab52dbbec37019a4cde))


### Chores

* go live ([#2](https://github.com/RetellAI/retell-python-sdk/issues/2)) ([a7ea29d](https://github.com/RetellAI/retell-python-sdk/commit/a7ea29d9d2c2680bed319eed192094f22f1265ad))

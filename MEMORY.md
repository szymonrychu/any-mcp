# any-mcp memory

Lessons that outlive a session. Newest first.

## 2026-11-28 - S-99: markers, complexity baseline, B3 deletions

Markers unit/integration/e2e/live/critical registered with --strict-markers; critical lane (`mise run test:critical`, CI job test-critical) covers plugin discovery, registry, the stdio CLI, the HTTP transport incl. auth, and the config secret-hiding test. Ruff gains C90, PLR0911/0912/0915, RET, ERA (max-complexity 10); existing complexity hits carry a noqa baseline, remove it when the function is touched. Deleted as config/structure/docs tests: test_docs_reference, test_docs_links, test_package, test_release, the docs-text tests in test_docs_snippets and the defaults/validation-refusal tests in test_config (the bearer-token redaction test is kept); behaviour tests (env expansion, python_path, config_from_plugins, json load, harness snippet run) stay.

## 2026-10-27 - any-mcp is generic, plugins come from sources

Reverses the 2026-10-24 entry "orchestrator plugin is built into any-mcp". User request: any-mcp must be reusable outside this platform, so it carries no platform plugin. `any_mcp.orchestrator` is removed with no shim (v0.5.0, breaking); the platform plugins live in any-mcp-tatara-plugins (`orchestration/orchestrator`) and reach a server through `plugins[].source` and `any-mcp plugins install`. agents-orchestrator now renders the orchestrator entry with a `source:` at a pinned plugins-repo ref, beside the any-mcp tag, instead of relying on one any-mcp release.

## 2026-10-26 - session messaging tools, no config key

v0.4.0 adds `sessions_list` (`GET /agent/v1/sessions`) and `session_send(slug, text)` (`POST /agent/v1/sessions/{slug}/messages`, `slug` only in the path, body `{"text"}`) to the orchestrator plugin. `OrchestratorConfig` gains no key for them: the orchestrator renders the two tools for every session and its server decides what each caller may list and send (superleader rule), so a config key would only have to move in lockstep with the orchestrator for no gain. The plugin always lists eleven tools; the rendered `allow` list stays the visibility control.

## 2026-10-24 - orchestrator plugin is built into any-mcp

The orchestrator plugin (`any_mcp.orchestrator:OrchestratorPlugin`) ships inside any-mcp (option a), so the orchestrator's agent onStart needs no extra pip line and no second package to pin: the one any-mcp release carries every agent-to-orchestrator tool for hive, cluster-scaling and agent-init-scripts. Tool visibility is set by the rendered entry's `allow` list, not by the plugin.

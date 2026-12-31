# Compose technology profiles

Start with the resolved dependency graph, compiler targets and actual runner. Record versions separately for each root. Read applicable versioned official guidance and release notes before prescribing flags. Consult Modern Web Guidance for relevant browser decisions. If unavailable, label guidance provisional and use only verified capabilities. Apply binding policy first. Keep a single owner for overlapping checks. Escalate contradictory mandatory rules before touching configuration.

| Evidence | Native route and version check | Failure and legitimate neighbor |
| --- | --- | --- |
| TypeScript or JavaScript | Resolve effective tsconfig, package module mode, runtime target and type-aware lint coverage per file | Reject unhandled promises where supported. Accept explicit handling. JS outside the type graph needs separate proof |
| React | Check installed hooks rules and framework server/client boundary | Avoid purchase on mount or mirrored derived state. Allow external subscriptions with teardown. Exercise remount |
| Python | Resolve interpreter range, environment and tool targets from project files | Avoid competing Ruff format and Black writers on the same files. Allow disjoint roots. Run existing test selection |
| Dart and Flutter | Compare SDK constraints, analyzer includes and resolved plugins | Check disposed state updates against guarded widget lifecycle. Exercise platform paths on a device |
| SQL and data | Match migrations to engine dialect and schema version | Test constraints and transactions on isolated data. A parser cannot establish rollback |
| Node.js, Fastify and backend | Match engine, plugin compatibility and registration scopes | Exercise malformed payload rejection and accepted schema through existing request injection. Check shutdown |
| Web | Match supported browser targets, native semantics and accessibility checks | Exercise keyboard focus and fallback on supported engines. A DOM mock cannot prove rendering |
| Mobile | Identify minimum OS and native plugins | Exercise interruption and restoration on supported devices. Mark missing OS coverage |
| Desktop | Inspect runtime version, process boundaries and packaging | Verify denied and permitted IPC through the actual bridge. Browser-only tests leave a gap |
| Workspaces | Trace package graph, code generation and task filters by manager version | Include consumers of changed contracts. Keep unrelated packages scoped |
| Identity | Match configured provider and claim contract | Verify owner and cross-account denial with isolated identities. Never use live credentials |
| AI | Match provider adapter and schema revision | Check simulated malformed output and valid response, redaction and budget. Live behavior remains unverified |

For a TS web client and Dart mobile client consuming one changed schema, verify the producer once and both consumers on their own targets. Preserve distinct tools. When an unfamiliar manifest is the only evidence, report its path, identify a version source and research the official validation route. Leave enforcement unverified if no authoritative match exists.

## Decide responsibility before selecting tools

Trace from a shipped entry, packaging manifest, route registration or actual test collector. Record path, owners, roles, evidence and uncertainty. A registered API under api/test is still server code. A shared contract inherits all consuming checks. Split development scripts, operational scripts, CI automation, integration fixtures, tests, infrastructure, database migrations, assets, documentation, generated output and configuration by use. Preserve multiple roles. Widen uncertain impact to the owning workspace.

For a browser client with a mobile consumer, check browser compatibility on the client and the mobile analyzer on the device project. Check shared serialization on both. Keep an existing supported Ruff invocation for a Python service. For an unfamiliar extension record the compiler or owner needed to verify it. A formatter selection needs only scope, writer, check mode and existing configuration.

For each applicable category name one canonical rule. Compare editor, staged, fast, full, fix and acceptance paths by resolved version, config, included paths, type information, severity, budget and exit. Fast subsets advertise omissions. Fix writes only by request and requires an independent check of the result. Treat undocumented differences as gaps.

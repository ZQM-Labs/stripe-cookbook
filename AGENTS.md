# AGENTS.md — ZQM-Labs/stripe-cookbook

## Identity
- Repository: `ZQM-Labs/stripe-cookbook`
- Brand context: ZQM Labs; verify actual ownership for shared or legacy components.
- Visibility at installation: public.
- Repository role: Technical cookbook/reference for stripe; distinguish upstream behavior, ZQM-authored guidance, tested versions, and local modifications.

## Institutional context
This is a public repository: include only approved public information. Do not copy private institutional records, client data, internal architecture, private endpoints, or operational details here. Request authorized context from the owner if nonpublic decisions are needed.

## Rules
1. Read this file, README, contribution guidance, local instructions, and relevant source before changes. Stricter local instructions take precedence.
2. Preserve disclaimers, privacy/licensing notices, synthetic-data labels, evidence limitations, and statements of what the system does not prove.
3. Do not invent capabilities, metrics, provenance, test results, production readiness, live hosting, scheduled events, checkout, fulfillment, or deployment state.
4. Treat public-domain status, public-record access, license terms, and redistribution rights separately. Verify source/field rights and privacy before acquisition, transformation, display, or publication.
5. Keep secrets, credentials, private infrastructure identifiers, client-confidential data, protected personal information, and unverified internal endpoints out of source, logs, fixtures, builds, and public artifacts.
6. Distinguish observations, derived estimates, synthetic fixtures, and AI inferences. Record provenance, version, CRS/units where relevant, lineage, coverage gaps, uncertainty, and review state.
7. Make scoped, reversible changes. Read before writing; record branch/commit; fetch changed files again and verify. Never claim checks not run.
8. No merge, deployment, DNS, production settings/data, secret changes, repository visibility/ownership/archive changes, or recurring costs without explicit authorization.
9. Run relevant checks only; report skipped checks accurately.
10. Keep Computing and Labs distinct. Cross-brand dependencies require explicit ownership, interface, and data-flow contracts.

## Acceptance
- Confirm scope and behavior from current source, not the repository name alone.
- Update docs/provenance when interfaces, schemas, datasets, procedures, or public claims change.
- Report outcome, evidence, blockers, and next action.

## Production-directed engineering and documentation

Work continuously toward the most complete, maintainable, secure, and deployable state appropriate to this repository's verified purpose. Production deployment is an engineering objective, not a claim of current readiness or blanket permission to deploy. Libraries, cookbooks, templates, research archives, prototypes, and documentation should reach their appropriate release, publication, reproducibility, or operational-readiness target—not be forced into a hosted-service model.

- **Implement, don't stop at plans:** when authorized and supported by source evidence, close concrete readiness gaps with bounded code changes. Maintain explicit acceptance criteria and distinguish complete, blocked, deferred, and unverified work. Do not impose arbitrary scope limits; continue safe work until an approval gate or real blocker.
- **Descriptive codebase:** use clear module boundaries, names, types/contracts, explicit configuration, cohesive functions, predictable errors, secure defaults, and comments explaining rationale/invariants. Remove stale or dead code only after checking references and compatibility. Add focused tests for behavior, edge cases, failure modes, and regressions.
- **Comprehensive docs:** keep README, architecture, setup, configuration, API/CLI/UI contracts, schemas/data models, dependencies, security/privacy, data provenance/rights, test procedures, known limitations, deployment/release, monitoring, backup/restore, rollback, and operator runbooks aligned with actual implementation. Document non-goals and maturity. Mark proposed, simulated, placeholder, and unverified capabilities explicitly. Update docs in the same work unit as code.
- **Production readiness:** design for reproducible builds, supported dependencies, least privilege, validation, observability, performance, accessibility where relevant, data integrity, backup/recovery, and maintainable operations. Separate development/test/staging/production; document environment variables without secrets. Prepare packaging, migrations, health checks, release notes, smoke tests, runbooks, and rollback procedures where applicable.
- **Refresh stale resources:** check authoritative upstream sources for outdated dependencies, API/provider docs, links, examples, standards, datasets, schemas, templates, and runbooks. Refresh when safe and in scope; assess compatibility, breaking changes, licensing, deprecations, migrations, and transitive impact. Preserve lockfiles, pins, checksums, provenance, and historical audit records. Never guess a replacement; mark unresolved resources stale/unverified and record the evidence date/version.
- **Evidence and release gates:** verify changes by reading them back and running relevant deterministic checks where feasible; state what was not run. Never overstate tests, conformance, readiness, deployment, or runtime behavior. Production cutovers, live traffic, DNS/origin changes, production data mutations, secret changes, paid services, and other consequential external actions require explicit user authorization. Preserve all existing security, rights, privacy, brand, and repository-specific approval gates.

A meaningful completion should leave implementation (or a specific evidenced blocker), descriptive documentation, refreshed relevant resources, appropriate validation, and the next readiness gap. Preserve all existing disclaimers, privacy/licensing notices, synthetic-data labels, evidence limitations, and stricter local instructions.


## Mandatory ZQM Wiki pre-flight and post-flight

Before every ZQM work unit—including research, planning, audits, recommendations, implementation, and operations—authorized agents must inspect the current canonical institutional Wiki directly on GitHub and this repository's instructions, open/recent PRs, source, and local constraints. If required institutional context is inaccessible, mark affected work BLOCKED. After every outcome, including no-change, blocked, and deferred work, reconcile evidence, update institutional records when warranted, read back and verify changed files, and report explicit pre-flight/post-flight gate status. No-change outcomes must explain why no Wiki update was warranted. The institutional Wiki is private; do not add private Wiki URLs, internal infrastructure, client data, or private project information to this public repository. Preserve stricter local controls. Payments, fulfillment, and production mutations remain separately approval-gated; no merge/deploy without explicit operator approval.

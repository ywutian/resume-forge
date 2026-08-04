# Engineering bullet rules

## Core formula

Prefer:

`Action + concrete artifact/system + technical mechanism or decision + engineering/user impact`

Use verified numbers when available. Without a verified metric, state a concrete effect such as:

- exposed failures before deployment;
- enabled replay, audit, or recovery;
- enforced structured contracts;
- isolated tenant, customer, or session state;
- prevented stale or duplicate work from corrupting state;
- accelerated rollout or integration;
- made regressions measurable;
- improved debuggability, reliability, latency, or cost control.

Treat STAR as an evidence check, not a sentence template. Include only the context needed to understand the difficulty, make the candidate's action clear, and state a supported result.

## AI agent and LLM systems

Prioritize agent harnesses, tools and permissions, orchestration, routing, structured outputs, retries, timeouts, traceability, retrieval/memory lifecycle, model strategy, evaluation, latency, and cost.

Pattern:

`Built [agent system] with [tools/orchestration/contracts], adding [reliability or economic controls] to [supported effect].`

## Evaluation and model strategy

Show what was evaluated, how, and what decision it enabled: datasets, production-like traces, frozen fixtures, failure taxonomies, rubrics, graders, metrics, ablations, bakeoffs, regression checks, and release gates.

Pattern:

`Built [evaluation workflow] from [dataset/traces], using [metrics/rubrics/ablations] to [diagnose regressions, compare approaches, or gate releases].`

## Backend, data, and distributed systems

Prefer service boundaries, state machines, queues, concurrency, idempotency, consistency, database design, streaming, failure recovery, observability, security, and integration boundaries.

Pattern:

`Designed [service/data path] using [architecture], handling [failure or concurrency constraint] to [supported operational effect].`

## Full-stack, mobile, and product

Show the end-to-end user or operator workflow rather than listing screens. Connect client behavior, service contracts, state, instrumentation, reliability, and iteration.

Pattern:

`Shipped [workflow/product] across [client and service boundary], enabling [supported outcome] with [key mechanism].`

## Infrastructure, platform, and developer tools

Prefer repeatability, deployment safety, policy enforcement, observability, debugging speed, multi-tenant controls, performance, cost, and developer adoption.

Pattern:

`Established [platform/tooling capability] through [automation/contracts/guardrails], enabling [team or operational effect].`

## Founding and zero-to-one work

Prove agency through scoping, customer discovery, architecture, cross-boundary shipping, deployment, evaluation, operations, and turning one-off learning into reusable systems. Avoid unsupported claims of company-wide ownership or generic phrases such as `worked in ambiguity`.

## Compression

- Start with Built, Designed, Architected, Shipped, Implemented, Established, Developed, Improved, or Led when accurate.
- Avoid `Responsible for`, `Worked on`, `Helped`, `Utilized`, and `Leveraged` as the main verb.
- Keep one primary achievement per bullet.
- Include technologies only when they explain the mechanism or satisfy a material requirement.
- Remove generic adjectives such as scalable, robust, cutting-edge, seamless, and innovative unless the bullet proves them.
- Keep most bullets to one or two rendered lines.

## Grammar and consistency

- Use present tense for genuinely ongoing work and past tense for completed work.
- Keep verbs parallel within each entry.
- Standardize names, capitalization, abbreviations, and technical terms.
- Define uncommon abbreviations on first use unless the audience will know them.
- Remove duplicated ideas across Summary, Skills, Experience, and Projects.
- Read every bullet aloud and rewrite keyword chains into natural professional language.

## Rewrite check

For every bullet, ask:

1. What concrete artifact or decision did the candidate own?
2. What mechanism makes the claim credible?
3. Why did it matter?
4. Is every number and strong word supported?
5. Does the wording respect team attribution and disclosure boundaries?
6. Does the sentence sound natural when read aloud?

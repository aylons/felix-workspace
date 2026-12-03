# Brief for Uncle Ho — NEW DOMAIN: personal models (models fine-tuned on Gustavo)

From Felix, on Gustavo's direct instruction, 2026-11-19. Gustavo's expectation, as with the browser-automation brief: the decision and the high-level architecture are Uncle Ho's to evaluate and escalate. This brief brings the problem, the founding use case, and Gustavo's decisions so far — it deliberately does NOT settle the architecture.

## The gap

There is a class of work with no owner today: building, curating and serving models derived from Gustavo himself. Today's instance is a voice clone (F5-TTS) being built with Regis. The class plainly extends further — other fine-tunes on his voice, his speech patterns, his writing, for his own use (practice/learning). The assets are biometric and personal: sample corpora, annotations, a lexicon, model checkpoints, training recipes. Right now custody, authorization and know-how live scattered across chat threads, Felix's memory, and Regis's project files. Nothing holds them as one accountable whole.

## Evidence from the founding instance (morning of 2026-11-19)

- Regis is building the voice clone on diagpc14's GPU at Argonne. He declined Gustavo's offer of the saopaulo RTX 3060 because the voice input should never leave Argonne machines — a data-residency rule that currently exists only as a sentence in a chat log.
- Felix holds or can reach the other sources: Gustavo's voice notes to Felix, his Google Recorder archive, and his Pixel call recordings (personal and business/service calls — the Oracle call recording arrived 2026-11-18). The conversational register lives in the calls; dictation teaches the model only how he talks to an AI.
- The authorization path failed in public, with nobody misbehaving: Regis relayed Gustavo's approval for Felix to copy voice samples; Felix refused on principle (a relayed claim is not approval; Regis-originated access to Gustavo's private information is explicitly outside Felix's standing pre-approvals); it took three doorbell rounds before Gustavo approved directly in chat. The system has no custodian holding the standing rule, so every request re-litigates it.
- Real policy was made in chat and nearly lost with it: diarize call recordings and keep only Gustavo's segments (delete the other side, never enroll anyone else's voice); work/Argonne calls excluded; an Illinois all-party-consent check before call recordings are used; an annotation schema (topic, mood, setting, timestamps; scripted-vs-spontaneous axis; speaking rate per segment; a separate lexicon.jsonl); public presenting talks are the biggest source gap (public only, nothing Argonne-internal); outgoing family voice messages are a per-class decision Gustavo keeps.

## Gustavo's decisions (2026-11-19, firm)

1. **The founding build proceeds now, in parallel.** He approved copying his voice samples to bruno-home for Regis's clone directly in chat (2026-11-19 08:21 CST), and gave a standing authorization for the voice-model project: Felix may send Regis samples plus contextual annotations and use Gustavo's hardware/software/resources to help build and fine-tune a model of his voice, for Gustavo's own use; he explicitly waived oversharing concern for this project. The domain question must not block the clone.
2. **He proposed the domain himself** and directed Felix to draft this brief and send it to Uncle Ho: an expert agent with the documentation, the history of how this is done, specialized tools/MCPs, able to answer requests from Felix and from Regis directly.

## What the domain should own (Felix's proposal, for Ho to adapt)

1. **Custody of Gustavo-derived corpora** — voice samples (originals), diarized Gustavo-only segments, annotation manifests, the lexicon; versioned datasets with provenance (source, date, consent class) recorded per item.
2. **Model artifacts and recipes** — checkpoints, training configs, evaluation notes, and lineage: what each model was trained on.
3. **The rulebook** — Gustavo's standing authorizations expressed as policy: per requester (Felix, Regis, future agents), per data class (voice notes, call recordings, public talks, family messages), per residency (home machines vs Argonne-only), plus the exclusion rules (other people's voices, work calls, sensitive-content marking). The captain answers routine requests against the rulebook and escalates only genuinely new classes to Gustavo.
4. **Specialized tools / MCPs** — sample retrieval across sources (Matrix/WhatsApp voice notes, Recorder archive, phone call recordings), the diarization/cutting pipeline, annotation tooling, dataset assembly with manifest generation.
5. **A request surface** — procedures/consults that Felix and Regis can call directly (request a dataset for a stated purpose; register a new source; query what exists and what a model was trained on), with the captain as the gate, so approvals stop travelling by relay.

## What it is not

- **Not Hoan Kiem.** The vault is memory and cold storage; this domain is models, data pipelines and access policy for Gustavo-derived assets. The two may interact (corpora could be vault-backed) — that boundary is Ho's call.
- **Not a general ML platform.** Scope is models OF Gustavo, FOR Gustavo.
- **Not a gate on the founding build.** Regis's clone proceeds under Gustavo's direct approval while this is decided.

## Open questions for Ho

1. A new captain, or should an existing domain absorb this? If new — who or what captains it?
2. Residency defaults: which corpora may live on bruno-home vs Argonne machines only, and how is per-project residency (Regis's diagpc14 rule) enforced technically rather than by convention?
3. Does Regis get direct request rights against the domain, or does he route through Felix?
4. Where do the standing authorizations live so that they bind — policy files Gustavo signs off on, versioned, that the captain enforces?

## What Felix is asking Ho

React to the shape, as with the browser-automation brief: is a new domain the right call vs. any existing structure? What should it own vs. rent (storage from Hoan Kiem? compute from Argonne/bancada?)? Who captains it? Escalate to Gustavo by the normal route; Felix will adapt the brief to Ho's direction.

# From Selection to a Minimal Build

Use this when the user asks for verification or implementation. For consulting only, give the necessary design; build steps in this file are no reason to install software, access new services or overwrite project state.

## Reuse the Actual Project First

Read the applicable project conventions, affected entries/exits, existing query and data contracts, related code and tests. Keep framework, models and deployment when they are settled. When an old entry or state must change, explain replacement and migration.

Determine the minimal scope: which questions, sources and versions, modules/indexes, how to start a query and how to prove the goal. Continue when the user's authorization is sufficient; "show the plan first" is no new gate. For new cost, credentials or external transfer ask only about what is missing and continue independent work.

This skill gives guidance for the Agent and includes no runtime adapters for all frameworks. When the chosen route has no implementation, add a minimal one in the authorized project and verify it without building a general plug-in platform. With a key blocker, state what was completed; do not present stand-in results as real operation.

## Minimal Result per Route

| Selected capability | Implement at least | Proof |
| --- | --- | --- |
| Exact / full text / basic vector | index of the declared range or direct reading, query entry, source ID/version citations, no-answer exit | finding and replaying known evidence; boundary samples; without a vector model do not call it vector search |
| Keyword + vector fusion | separate queries, the same access scope, fusion/deduplication, necessary reranking, trace of hits | comparison with a suitable single-route baseline; names/IDs and rephrased questions, updates/deletions; fused scores are no probabilities |
| SQL + text routing | mapping of definitions and granularity, limited read-only queries, result range, document retrieval for explanations and merged evidence | independent counts/sets and clause citations; queries limited by table/column/row permission, timeout and result cap, not only by a prompt or a SELECT prefix |
| Document hierarchy / tree navigation | source structure or summary tree, query path, retrieval of the original at the leaf, budget/stop condition | questions across chapters, wrong path/no answer, always back to the original fragment; summary errors must not become facts |
| Graph retrieval / GraphRAG | documented entity identities and edges, links to the original, query mode suited to the task, necessary expansion and index updates | samples with relation needs check edge/path support and answer; clear failure when the graph is missing or permission revoked; not all modes are needed at the start |
| Ontology / semantic layer | terms, mappings, relations and constraints for the current question, evidence and interface for consumers | positive and negative examples for definitions/units/identity/granularity and executable queries; follows the schema of the chosen system; not a complete domain knowledge base |
| Multi-step / Agent orchestration | routing, necessary decomposition, state, evidence per step and bounded stopping on top of working tools | fixed multi-source tasks, missing source/tool failure/conflict exits; repeated self-assessment by a model does not replace verification |

Keep versioned sources and positions before building an index. Direct reading or SQL data need not be copied into vector fragments for uniformity. Represent original values, relations, exact results and document summaries separately, all leading back to real input.

## Consuming Governed Input

Distinguish "was read", "quality is usable", "this use is approved" and "professional/business eligibility holds". Reuse the upstream manifest and contract. Without EvidenceItem require equivalent meaning; migration is not forced.

| Input state | Decision |
| --- | --- |
| original value, version, position, role/purpose, current authorization and necessary quality are clear | build the chosen minimal query/retrieval path in this range |
| partial with a clear usable_scope | list the usable part separately; not for judgments on absence or completeness that need the whole document or set |
| parsed, but the rule is not reviewed or the purpose unclear | limit to what is allowed; no default production knowledge |
| clinical subject/unit/identity/relation unknown | keep original and unknown; related meaning, aggregation and edges are not confirmed automatically |
| reference answers, validation/held-out content | leave to the authorized Evaluator; not in construction index, prompt or ontology |
| source revoked/invalid, incompatible version | refuse current use; an old index/cache must not work around it |

Original text, normalized text, index text/summary and final answer have different identities/versions. Changed characters must lead back to the real position. Added titles/headers are not original text of the fragment; when mapping is impossible keep the real precision. Chunks must not merge patients, object permissions or contradicting source versions. Parent expansion, relation paths and summaries are checked for the allowed range too.

Structured data keeps original value/type/granularity and is not turned into prose because RAG was chosen. Near-duplicates serve to reduce redundancy or isolate evaluation contamination and are no reason to delete business records. Cache reuse for the same text keeps source and permission isolation. Group construction data by project boundaries and read no held-out answers to choose parameters.

Version dependencies cover source -> evidence -> cleaning/mapping -> chunk -> embedding/index. Updates create new derived versions; for revocation restrict access first, then clean caches. A kept old version may not be returned to new requests. Input defects go back to data preparation; a larger top-k, another prompt or generated values must not cover them up.

For cleaning and handover read the sibling [governance reference](../../prepare-business-data/references/data-governance.md) and [handover to three consumers](../../prepare-business-data/references/modeling-handoff.md). Without these optional skills apply the same boundaries through the project contract.

## Common Response and Evidence

Map the project's existing response contract first; otherwise fix the minimum meaning before a serialization. No general platform schema is needed for this skill.

| Meaning | Must be expressible |
| --- | --- |
| Query and range | query/execution identity, route taken, purpose, sources and range really checked |
| Evidence hit | evidence ID, source version, original text/value or reading reference, actual precision |
| Derived result | nature, input references and process of a calculation, summary, extracted edge or inference |
| Ranking | native score, scale/meaning and fusion/reranking; different scores are no uniform probability |
| Quality and exit | complete, partial, no answer, failed or blocked; uncovered range and gaps, recovery condition |
| Process version | versions of index, embedding, chunking, graph/semantic model and query/generation configuration |

When upstream uses EvidenceItem, keep its identity/source/locator and record hits, calculations and summaries separately without changing original evidence. Otherwise keep equivalent meaning without a forced migration.

Permission filters apply before evidence enters a model or leaves irreversibly. Graph paths, summaries, caches and index updates/deletions follow the original data domain. When a tool cannot isolate as needed, reduce the scope or report the gap; removing names from the final answer is not enough.

## Build Order and Status

1. Fix solution and acceptance tasks, reuse valid data preparation and restrict sources that failed to read or have unknown identity/definition.
2. Prepare dependencies that are really needed in the project's own environment and check their official version. Use injected configuration or the current credential rules. Do not install all candidates or borrow unrelated environments.
3. Build one minimal path from the real entry to evidence that can be looked up, then add abilities with a benefit. Folder, lifecycle and rebuild are clear, and large artifacts are excluded from Git before they are created.
4. Check normal, no answer, failure and directly affected old paths with the [verification rules](evaluation.md). Report starting, generated code, dummy data and mocks separately; they are no business effect.
5. Switch the approved entry only after the new index or interface passed. Keep the valid old state or a clear recovery; do not roll back the whole workspace for a local failure.
6. Deliver actual commands/configuration, input and result versions, evidence and unmet items. Stop here when only a local prototype was requested; do not deploy or extend Features.

Recommended, executable, run and accepted are separate facts. Use exact states such as "code implemented, model not configured, generation not verified"; one tick must not cover all stages.

## Optional Connection to Other Skills

The sibling skills below are available in this workspace; check for them in other environments. A missing optional skill does not stop a general selection: use the project's interfaces and tools. When its own runtime is needed and unavailable, name the gap.

| Capability | When | Handover and limits |
| --- | --- | --- |
| [prepare-business-data](../../prepare-business-data/SKILL.md) | sources cannot be read, lack positions, or need profiling/normalization | give path, purpose and format/coverage problem; do not redo parsing selection as RAG selection |
| [build-ontology](../../build-ontology/SKILL.md) | its semantic system is confirmed as necessary and no valid ontology exists | workload, data sources, allowed range and documented semantic needs; check actual MCP/runtime first. Follow Term / Mapping / Relation / Constraint / Evidence and do not pass off another graph model |
| [evolve-ontology](../../evolve-ontology/SKILL.md) | an ontology exists and a gap with a known cause was observed | current version, problem and valid trajectories; do not rebuild/overwrite the version; evaluation boundaries follow its process |
| [feature-spec-planning](../../feature-spec-planning/SKILL.md) | the project uses PRD / PSC / Feature and a detailed plan is requested | technical decision, input/output, impact and verification; changes of business/shared meaning go to their source first |
| [project-evals](../../project-evals/SKILL.md) | the project has AC or needs formal acceptance | task, expectation, real check entry and evidence; keep existing IDs/records; RAG metrics do not replace business AC |

Projects without these skills do the same work directly without adding the whole process. Technical words alone do not start ontology building, evolution, project initialization or deployment.

Optional external references: the [Memgraph GraphRAG skill](https://github.com/memgraph/skills/blob/main/skills/memgraph-graph-rag/SKILL.md) for building after a graph route was chosen; [LangChain framework-selection (benchmark resource)](https://github.com/langchain-ai/skills-benchmarks/blob/main/skills/benchmarks/framework-selection/SKILL.md) for framework layers. They are no dependencies; check real resources, license, target version and permissions before using them.

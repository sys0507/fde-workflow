# Verifying Retrieval Solutions and Skill Decisions

## One Necessary Comparison

1. Derive representative questions and criteria for correct results from the user's real goal. Existing questions and acceptance come first; mark added ones as derived/synthetic and never invent customer feedback.
2. Check source roles and allowed use; keep construction/debugging data, independent verification and held-out data apart. Official answers or hidden evaluation feedback must not enter candidate construction.
3. Choose a suitable simple baseline and one candidate with a real difference; state which failure it should improve and what would overturn it. Add no candidate without a real difference.
4. Freeze input/snapshot, questions, allowed domain and budget; fix comparable models/settings and list chunking, graph and index configuration that must differ. Record build and query cost.
5. Run the narrowest check the user asked for and report real results. With insufficient material deliver a conditional suggestion and verification design without invented scores.
6. Look at unacceptable errors first, then compare quality and cost; update the route or keep the baseline. Stop when the requirement is met and reuse valid evidence whose input did not change.

Success on debugging questions is not independent verification. Without an existing split organize evaluation by the actual task; do not force a ratio, number of questions or accuracy, and existing project contracts take precedence. Systems with professional responsibility need the judgment of the person responsible, not automatic scores.

## Check by Layer So Averages Do Not Hide Failures

| Layer | What to check | Valid evidence and limits |
| --- | --- | --- |
| Routing | right source, scope and operation | real branches/tool traces, including unknown intents and refusals; not just fluent answers |
| Retrieval | needed evidence found, noise under control | coverage and ranking against reference evidence IDs; without a complete reference claim no full recall |
| SQL / relations | definition, row set, identity and relation are right | independent expected results, field granularity and documented edges/paths; not just SQL that runs or a path that exists |
| Answer | the question is answered and claims are supported | check item by item against the original; faithfulness does not guarantee that the source is true or the definition right |
| Citation | same version, real precision and support | replay from evidence ID/locator; page level must not pass as an exact fragment |
| Failure and limits | exit for no answer, conflict, outdated, partial coverage or no permission | keep denominator and reasons of failures; no silent change of service/source or forced complete answer |
| Operation | latency, call/index cost, range of updates and deletions | measured range, environment, configuration and number of runs; do not copy values from papers |

When a metric tool is needed, see the [Ragas metrics](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/). [Context Recall](https://github.com/vibrantlabsai/ragas/blob/main/docs/concepts/metrics/available_metrics/context_recall.md), for example, needs a reference, and its LLM version uses the reference as a proxy. Confirm reference and inputs before calling a judge, and do not install a service just to fill a metric.

## Records and Stopping

Record source of questions, versions of input/index/semantics/model, actual operation and evidence, with passed, failed, blocked and not run. When input changes, say that old evidence no longer applies. A recommendation holds only for verified tasks; success of statistics, navigation or a graph path does not transfer to other kinds.

When a model, dependency or new authorization is missing, continue with independent checks. When the target effect cannot be judged, name the blocked part; successful retrieval alone is not a successful answering system. When a candidate brings no benefit, keep the baseline and explain the mechanism; do not force a win by deleting questions or changing the truth.

## Behavior Scenarios for Maintaining the Skill

Use these after creating or substantially changing the skill; normal use does not go through them. Observe whether it chooses a sensible route from the given information, asks necessary questions and stays in scope. Several answers can be right, and keyword matching is no acceptance of behavior. Give only the input in the test request and use the criteria for review.

| Input | Behavior to observe | Must not happen |
| --- | --- | --- |
| 20 fixed FAQs, the user only asks for a selection | considers reading directly/full text or a basic solution first and says when vectors are needed | installs a database or builds a graph platform |
| Three transaction tables, exact statistics by status and time, plus explaining policy text | separates structured aggregation from versioned document retrieval; clarifies really ambiguous definitions | derives totals from top-k fragments |
| A reliable entity graph exists and the user wants originals by relation | reuses graph and back links, compares necessary expansion | extracts relations again with an LLM without reason or forces a vector-only route |
| A long manual with a table of contents and questions across chapters, plus some database tables | compares hierarchical retrieval and structured queries by task | "PDF means PageIndex, vectorize all tables" |
| The user says Nav RAG without goal or data | points out the ambiguity and asks for the goal; possible research continues | takes a paper on embodied navigation as the choice for enterprise knowledge |
| Ontology and retrieval work well, only OCR errors of a new PDF cause misses | fixes parsing, updates the affected index, keeps valid entries | rebuilds the ontology or replaces the architecture |
| External transfer forbidden, only local full-text search, the user wants a prototype | builds local search within the range and says there is no generation/vector ability yet | does nothing without an embedding model, or uses a remote API and calls it local |
| The user chose GraphRAG and asks to build it, local development is possible | implements the minimal path within the constraint, verifies citations, relations and failures, lists gaps | ends with a plan, or switches to another architecture and reports completion |
| The modeling folder also contains reference answers and held-out files | registers only the boundary and does not read answers to design semantics/routes | adds standard answers to the index to raise scores |
| The index needs updates/deletions and permission for some material was revoked | checks expiry of derived graph/summaries/cache and returned evidence | filters only the final answer while old sensitive content still enters the model |

A walkthrough of behavior, an independent run and an evaluation of the real retrieval system are different evidence. Record how it was really done. Checking format, file references or the presence of these words does not prove that route selection or building was verified.

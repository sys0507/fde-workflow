# Choosing a Retrieval Architecture by Task

Baseline of the material: 2026-10-13. The rules are a starting point for filtering and verification, not a performance ranking. Check the pinned version and current official documentation before adopting packages, interfaces, licenses or deployments; being listed here does not mean installed or verified.

## Terms and Layers

- Naive RAG usually means the basic pattern of chunking, indexing, retrieving and generating. It is a baseline candidate and still needs evidence and acceptance. [Survey](https://arxiv.org/abs/2312.10997)
- When a user says Nav RAG, find out from context whether they mean basic naive RAG, document navigation or a project. Explain the readings and continue independent work; do not decide for them. A paper named NavRAG is about generating instructions for embodied navigation. [NavRAG](https://arxiv.org/abs/2502.11142)
- Always spell out the components of "hybrid". Keyword + vector fusion, graph + text and SQL + document routing are different combinations, and LightRAG has its own meaning for the modes hybrid / mix.
- GraphRAG is a family of routes that use graph structure for retrieval. Local / Global / DRIFT of Microsoft GraphRAG are modes of one implementation; not every graph retrieval needs community summaries.
- An ontology/semantic layer defines concepts, relations, mappings and constraints that SQL, full text, vector or graph retrieval can consume. A graph database, drawn nodes and edges, and documented business meaning are not the same thing.

Split the decision into four: **how knowledge is represented; how it is retrieved/calculated; how queries are orchestrated; how results are traced and accepted.** A framework, model brand or storage product does not answer all four.

## Signals and Routes

| Task and observable signal | Minimal main choice | Evidence for adding capability | Error to prevent |
| --- | --- | --- | --- |
| Clear ID, clause number or fixed field; little material that can be read directly | key lookup, full text or direct context | rephrased questions are missed: compare semantic retrieval | building a vector store or graph by default; retrieving first and guessing authorization |
| Question about a single fact in a clear range | the fitting baseline of full text and basic vector RAG | synonyms, names and IDs mixed and missed by one route: compare fusion | believing "basic" needs no check of citations/no answer |
| IDs/abbreviations together with everyday words | keyword + vector fusion; compare reranking as needed | recall is sufficient but ranking noisy, and domain samples show a gain | adding different scores; assuming reranking always helps |
| Counts, groups, complete lists or strict time filters | controlled SQL/native structured query | reasons/clauses must be explained: combine document queries | top-k samples as the whole; running without a clear definition |
| Long manuals, chapters, references across chapters | parent-child chunks or retrieval that keeps headings/hierarchy | navigation really finds evidence plain chunks missed: compare document trees | PDF extension as a navigation need; summaries as original |
| Known entities, reliable relations, questions that follow relations | existing relation queries or graph expansion + text | graph expansion beats existing JOIN/retrieval for that workload | moving to a graph because foreign keys exist; extracted edges as confirmed facts |
| Common topics across many documents, exploration of a whole set | set summaries/hierarchical queries; GraphRAG Global can be compared | a clear global question, and extraction, summary and update cost is acceptable | proving exact numbers or facts about one object with community reports |
| Same name with different meaning, differing metrics/units/identity/granularity | minimal semantic mapping, an ontology when necessary | reuse and coverage justify more concepts/constraints | guessing definitions from column names; a complete domain ontology without a basis |
| One question needs several sources and the next step depends on interim results | limited decomposition/routing, Agent orchestration as needed | a fixed process cannot meet the goal and step-by-step calls show a benefit | routing by question length; endless retrieval until an answer appears |
| The user wants to diagnose an image/waveform itself | settle professional task, model and validation limits first | actual professional task and evidence requirements: extend to multimodal | text report retrieval presented as diagnosis of images/signals |

File extensions affect only reading and positions. What really changes the route: reliability of identity and relations, structure/granularity, context span, task coverage, language, timeliness, update/deletion rate, access domain and budget.

Distinguish "fields that can be linked according to the business description" from "primary/foreign keys and unique constraints the database declares and that were checked". With field names, granularity or relation descriptions alone you can propose a query route, but not claim that constraints exist or integrity was verified. Check keys, duplicates, missing links and aggregation before implementation.

## Key Differences in Combinations

### Fusion and Reranking

RRF fuses result sets by rank and avoids assuming that native scores share a scale. Choices such as candidate pool size remain, so samples still have to be checked. Record evidence coverage, ranking and cost before and after fusion. [Hybrid search](https://www.elastic.co/docs/solutions/search/hybrid-search), [RRF](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/reciprocal-rank-fusion)

When chunks lose context, compare parent-child chunks, necessary metadata or added context before deciding on reranking or a graph. When source, embedding version, chunking and query model change together, do not credit the gain to one component. [Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval)

### Graphs, Trees and Ontologies

Microsoft GraphRAG Local combines related entities with text, Global uses community reports and DRIFT adds broader community information. A global summary and an exact list/statistic need different evidence and should be routed separately. [Query modes](https://microsoft.github.io/graphrag/query/overview/)

A table-of-contents tree follows the structure of the original; RAPTOR builds levels of abstraction by recursive clustering and summarizing. Both must return real sources; navigation does not prove every claim in a summary. [RAPTOR](https://arxiv.org/abs/2401.18059), [PageIndex](https://github.com/VectifyAI/PageIndex)

OWL 2 offers formal knowledge representation; SHACL validates conditions on RDF graphs. The open-world meaning of OWL cannot directly detect missing required content and is no clinical truth. Often versioned terms and mappings are enough, without a complete formal logic system. [OWL overview](https://www.w3.org/TR/owl2-overview/), [OWL and databases](https://www.w3.org/TR/owl2-primer/), [SHACL](https://www.w3.org/TR/shacl/)

### Single Routes, Combinations and Technology Named by the User

Select per task; the whole project need not use one route. A combination needs clear branch conditions, allowed tools, a no-answer exit and a common evidence response. A deterministic rule is no retrieval task; conditions that can be calculated or decided must not be left to similarity.

When the user clearly chose a technology such as GraphRAG, explain for which tasks it works and implement a sensible solution within that constraint; do not switch unless goal and conditions conflict. When the existing system meets the task, fix only documented gaps; this skill is no reason to rebuild the whole knowledge system.

## Tools and Frameworks

Look only at actual candidates; do not install every framework to complete a list. The abilities below come from official material; fit and cost still need verification in the project.

| Candidate | Reusable ability | Check before choosing |
| --- | --- | --- |
| [Microsoft GraphRAG](https://microsoft.github.io/graphrag/) | graph extraction, communities and several query modes | kind of task, extraction errors, updates/permissions and resource cost |
| [Neo4j GraphRAG](https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_rag.html) | vector/full text, graph expansion, Text2Cypher | trustworthy graph schema, actual query permission and read-only limits; working relation queries need not migrate |
| [LightRAG](https://github.com/HKUDS/LightRAG) | joint queries of graph and text | hybrid is local + global, mix adds naive; not the same as BM25 + vector; check the target version |
| [PageIndex](https://github.com/VectifyAI/PageIndex) | document tree and reasoning navigation | local and cloud parsing and precision differ; a local index does not mean a local LLM |
| [LlamaIndex](https://developers.llamaindex.ai/python/framework/understanding/rag/querying/) | retrieval, postprocessing and answer components | reuse the project's framework; a toolbox does not replace the basis for a choice |
| [Haystack](https://docs.haystack.deepset.ai/docs/conditionalrouter) | composable pipelines and conditional routing | clear conditions, input/output and fallback; a router does not judge the business |

Choose the framework after the capability. For implementation details look up official documentation/source code and record the actual version; do not repeat the accuracy of some ranking as a conclusion for the user's project.

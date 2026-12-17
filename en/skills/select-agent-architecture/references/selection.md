# Choosing the Agent Layer from the Business Mechanism

The candidates below are not a ranking on one level. Products and frameworks overlap, and the [documentation of the target version](providers.md) decides the exact limits. The table gives reasons for filtering; it does not claim that a framework guarantees a correct business.

| Business signal | Compare first | Responsibilities you must add | When it is not needed |
| --- | --- | --- | --- |
| Few fixed steps, no long waits, dynamic tools or complex recovery | plain functions/task execution | clear failure and idempotency, logs and output | using an LLM alone is no reason for an Agent graph |
| Explicit review/quality/ticket states with pauses, recovery after restart and human handover | LangGraph, with LangChain adapters if needed | business state, real identity, checkpoints, replayed side effects, transactions for human actions | a single stateless task that plain code completes |
| The model selects among few tools by context, with a simple lifecycle | LangChain agent or the host's loop | limited tools, failure/stop, permissions, budget and result checks | deterministic rules must not be left to the model's free choice |
| Several independent tasks with different contexts/tools whose results are combined | AgentScope single Agent/pipeline, TeamPipeline if needed | role responsibilities, results/failures of subtasks, tool authorization, independence and cost | several Agents only to imitate job titles; agreement of models is no double check by people |
| Embedding a tool loop into your own CLI, script or workbench | Pi SDK (in process) or RPC (child process) | loading extensions, permission/isolation, events/cancel/recovery, session scope | only a business state machine is needed and you don't want to own the runtime |
| Replacing model, tool, session or policy components, with capacity to maintain it | DeepSeek Harness plug-ins | plug-in contract, dependencies and profile, lifecycle, compatibility with the target version | the stable main flow needs few nodes; upgrade cost of a developer preview is not the default |
| Persistent assistant for a person/team, repeated tasks and memory across sessions | Hermes Agent | identity/purpose/expiry of memory, tool authorization, verification of triggers and skill changes | isolation of patients/customers and formal responsibility records cannot rely on free memory |
| Code changes, tests, engineering batches or CI | Codex CLI/App/IDE, exec, SDK; Claude Code CLI (including non-interactive `-p`) | repository scope, sandbox/approval, real test results and taking over artifacts | a coding assistant does not sign for business experts |
| Persistent Codex sessions, events and tool approvals in a product | Codex app-server, or an SDK that meets the goal | protocol version, meaning of the end of events, linking approvals, model data flow and application authorization | one background task is enough; an experimental transport is no default production base |
| Embedding a general Agent loop with tools, permissions, hooks and session recovery | Claude Agent SDK (Python / TypeScript) | tool and permission scope, meaning of session recovery, linking hooks and approvals, model data flow and application authorization | a business state machine is enough; a tool permission is no business approval |

## Four Different Things to Keep Apart

- **Business object/state**: tickets, cases, orders, signatures and their versions, maintained by the source of business facts.
- **Execution state**: run, attempt, node, checkpoint, thread/turn/reply; needed for recovery, does not decide the final business state.
- **Model context/memory**: content for the model; may be summarized or cleaned, but cannot replace audit or original evidence.
- **Identity and decision**: who agreed to what in which scope, version and purpose; record the host's tool permission and business approval separately.

A thread is not automatically a patient, employee or business transaction. A role description is no authorization, a tool annotation no verified permission, persistent memory no responsibility record. State that people must be able to take over has to be identifiable outside the model context.

## Fixed Process, Dynamic Tools and Several Roles

List action dependencies and gates that must not be skipped first, then decide which nodes may let the model choose tools. Limit the model to parts that need judgment of meaning; code and business records decide preconditions and signing rights. Successfully formatted output is no authorization to execute.

Before several Agents, name independent deliverables, context/tool boundaries and who combines results, and verify that the split improves the task over one Agent or a fixed process. "Doctor, quality control, expert" as three role names do not require three Agents. A task that can be split is no permission to pass data across domains.

When the user has chosen a framework, check the goal within that constraint. When a change is needed, explain the concrete conflict instead of switching brands. Name the actual basis for maturity, running cost, maintenance and migration; do not decide by stars or marketing when nothing was measured.

## Output and What Would Disprove the Choice

Record for each workload the main choice, necessary mechanism, data flow, reuse, minimal verification and what would overturn it. When recovery causes duplicate payments or signatures, fix business idempotency first instead of expecting exactly-once from another framework. When a queue and database already serve the process, new graph orchestration has to prove its benefit.

There is no rule to run all candidates. Exclude those that fail domain, lifecycle or responsibility conditions, then compare one meaningful alternative. Stop adding components once the actual requirement is met.

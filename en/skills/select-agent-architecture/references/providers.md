# Official Capabilities and Version Checks

Baseline: 2026-10-13. Only differences that change a choice are kept here. Check target version, language SDK, interface/transport and actual environment before adopting something. "The vendor offers it" does not mean it was verified in the user's project.

## LangChain / LangGraph

LangChain provides models, tools and a configurable agent harness; LangGraph provides lower-level explicit orchestration, and the two can be layered. Existing Python functions and model clients can be graph nodes directly; not all business must be wrapped into a free tool loop. [LangChain](https://docs.langchain.com/oss/python/langchain/overview)

A LangGraph checkpointer stores the execution state of a thread, a store holds information across threads. The in-memory saver gives no persistence across restarts. The SQLite saver is for local development; choose the production store by actual storage and concurrency. [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence), [Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers)

`interrupt()` pauses for external input; resuming relies on the thread and stored state. The node containing the interrupt runs again, so side effects must be safe to replay. Even a write placed after the interrupt needs an idempotency check for the real failure window; one example does not prove that everything runs exactly once. [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)

## AgentScope 2.0

The official repository now centers on 2.0 with Agent, Toolkit, runtime/service and pipelines. In a TeamPipeline the leader assigns tasks, members work in separate contexts and results return to the leader. Tool confirmations can be forwarded per member, but the application still has to design business authorization and responsibility. [Official repository](https://github.com/agentscope-ai/agentscope)

The Team documentation read for this baseline resolved to `2.0.10dev` and marks the pipeline module as experimental. Both a normal end and reaching the maximum iterations may be marked SUCCESS, so it does not prove the goal. Pin the version before adopting it and check `reply_id`, pause/cancel, retention of member context and the real result state. [TeamPipeline](https://docs.agentscope.io/en/versions/2.0.10dev/building-blocks/pipeline/team)

## Pi

Pi offers in-process sessions through its SDK and a child process through RPC, which exchanges JSON records over standard input/output and suits hosts in other languages or custom clients. Do not assume that both load the same resources/extensions by default. [SDK](https://pi.dev/docs/latest/sdk), [RPC](https://pi.dev/docs/latest/rpc)

Extensions have the same OS permissions as the Pi process; they are no automatic sandbox. Check interfaces for tools, events, sessions and UI by version. Test cancellation and recovery over the whole business call, not just one cancel event. [Extensions](https://pi.dev/docs/latest/extensions)

## DeepSeek Harness

`deepseek-ai/deepseek-harness` is a plug-in based Agent harness built on Cordis, separate from DeepSeek model services and LangChain Deep Agents. It is officially marked as a developer preview with warnings about breaking changes. It suits cases that need their own plug-ins/lifecycle and can carry verification and maintenance; it is not a stable default for every business. [Official repository](https://github.com/deepseek-ai/deepseek-harness)

Check the specific plug-ins, profile, tools/policies, session storage and event contract. The documentation website returned no readable text when it was fetched for this baseline, so no unverified API or performance is listed here. Read the pinned source/documentation before integrating it.

## Hermes Agent

Hermes is a ready-made Agent with tools, sessions, skills and memory across sessions. Its documentation says that memory is maintained by tools, isolated by profile and injected as a snapshot at startup; several writers sharing one home interfere with each other. [Architecture](https://hermes-agent.nousresearch.com/docs/developer-guide/architecture), [Memory](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)

Consider it for persistent assistants, but settle memory boundaries per user/customer, expiry/correction and writable content first. Generated memory or skills are not reviewed business rules; where responsibility matters, only verified changes may enter the running path.

## Codex

Distinguish the entries: CLI/App/IDE for interactive engineering, exec for non-interactive tasks, the SDK of your language for programmatic tasks, and app-server for persistent sessions/events/approvals. All can be used in products, but harness, model access and hosted services have different boundaries. [Platform overview](https://developers.openai.com/blog/codex-as-a-platform)

Check SDK implementation and version separately. The official Python SDK currently controls a local runtime through app-server and has its own pinned runtime dependency; do not transfer internals of one TypeScript SDK version to all languages. [SDK](https://learn.chatgpt.com/docs/codex-sdk)

app-server provides protocols for sessions, events and approvals; methods/fields and transports differ between stable and experimental. The official pages and the local help of `codex-cli 0.153.4` both point out experimental limits, and WebSocket is not a supported production transport by default. Verify exact meaning with the schema generated by that version and official material. A public model list or an installed CLI does not prove that the account has access, the model is local or a call succeeded. [App Server](https://learn.chatgpt.com/docs/app-server)

For Codex questions prefer available official OpenAI documentation. Reading the installed version/help verifies the local entry. Do not read credentials to test an account or run paid tasks for research. A tool approval must not be mapped to a business signature of a doctor, finance officer or manager.

## Claude Agent SDK / Claude Code

Distinguish the entries: Claude Code (terminal, IDE, desktop) for interactive engineering, `claude -p` with structured output for non-interactive tasks, the Claude Agent SDK (Python and TypeScript) for embedding. The SDK provides the tool loop, permission control, hooks, MCP and session continuation. Parameters, permission modes and session meaning follow the official documentation of the target version; this workflow has not tested it at product level.

As with Codex, tool permissions and approvals of a coding assistant are no business signature; a session that can be continued does not mean a write happens only once; model access, data flow and billing must be verified for the actual account and deployment. Do not read credentials to test an account or run paid tasks for research.

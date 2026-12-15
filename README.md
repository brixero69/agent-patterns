# Agent Patterns

Six practical patterns we use when building AI agents for businesses, with a tiny runnable example of each core loop. No framework, no API key needed to run the examples.

By [Brixero](https://brixero.com) — AI agents and forward deployed engineering.

## The patterns

1. **Tool loop.** The model proposes a tool call, your code runs it, the result goes back. Stop on a final answer or a step limit. Always set the step limit.
2. **Plan, then act.** Ask for a short plan first, then execute step by step. Re-plan only when a step fails. Cheaper and easier to debug than free-form wandering.
3. **Human approval gate.** Anything that sends, pays, deletes or publishes waits for a person. Read-only tools run freely.
4. **Narrow tools, wide checks.** Give the agent few, specific tools. Validate every argument in code, not in the prompt.
5. **Evals before features.** Keep 20-50 real cases with expected outcomes. Run them on every prompt or model change.
6. **Log every step.** Store prompt, tool call, result and cost per run. When an agent misbehaves, the log is the fix.

## Run the examples

```bash
python3 examples/tool_loop.py
python3 examples/approval_gate.py
```

## License

MIT

# Synthetic task outline

This is a sanitized description of the workload, not the original prompt or a known trigger.

In a disposable local project, have a coding agent review a small patch, implement a correction, run a suite of offline tests, address fixture failures and repeat the tests. Give it several rounds of feedback in the same conversation. Ask it to finish with a concise report of changes, executed tests, skipped checks and remaining limitations. The observed workload involved many shell commands, file reads and edits and occasional structured task and session accounting calls.

For comparison across clients, record whether the reply completes, how many real tool calls the client receives, and how the four-word frequency changes over the reply. Separate the streamed content and reasoning fields in any authorized test traces. Preserve chunk order and distinguish upstream finish reasons from client-side conditions. The historical record here cannot supply those fields.

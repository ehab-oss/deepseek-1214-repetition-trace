# Repetition during a DeepSeek V4.1 Flash 1214 coding session

One field observation on the OrcaRouter route for the 1214 model ID, collected in LispM on Linux on 28–29 December 2026. After a long coding and testing session, the client recorded a single oversized reply ending in an output-limit condition. Repeated announcements of an imminent answer or tool call appeared in visible text. The final entry contains zero structured tool calls.

**Research question.** What diagnostics would distinguish repetitive generation from stream duplication or a reasoning/content boundary problem? The route was third-party. We cannot identify the responsible layer from this transcript or estimate the incidence rate.

[DeepSeek issue and measurement notes](https://github.com/deepseek-ai/deepseek-recipe/issues/24#issuecomment-8170234142) · [Chinese discussion](https://github.com/deepseek-ai/deepseek-harness/discussions/8425#discussioncomment-20854599)

## Reproduce the measurements

Run `python3 analyze.py` in this directory. It uses only the standard library and makes no network requests. It reproduces the counts from the masked reply and the anonymized event sequence. It does not call a model or reproduce the fault on demand.

| Measurement | Observation |
|---|---:|
| Earlier assistant entries | 450 |
| Distinct tool call IDs across the session | 605 |
| Original visible reply, trimmed Unicode code points | 250,382 |
| Original visible reply, UTF-8 bytes | 250,462 |
| Whitespace-delimited words | 40,643 |
| Distinct words, case and punctuation preserved | 2,841 |
| Most frequent overlapping four-word sequence | 1,637 occurrences |
| Most frequent four-word sequence in the final 32,000 original characters | 628 occurrences |

## What the files contain

- [Masked final reply](reply-masked.txt). A small vocabulary of 17 generic words including punctuation remains visible. Each other distinct whitespace-delimited word is replaced consistently by a label such as w42, in first-occurrence order. The labels are local to this reply and have no relationship to model token IDs. This preserves exact word order, equality, line breaks and repeated n-grams. It changes character lengths and removes semantic context.
- [Earlier and final conversation structure](conversation.jsonl). One row per top-level system, user or assistant entry, in transcript order. Each call is a pair of tool name and client-recorded status. DONE does not imply the subprocess exited successfully. Counts represent client history, which can differ from the context dispatched to the provider.
- [Observed tool fields](observed-fields.json). Argument names only, aggregated across calls. This is not the full schema exposed to the model.
- [Window statistics](repetition-windows.csv). Computed before masking over non-overlapping windows of 4,000 original Unicode code points. Each window is split independently on whitespace, so a boundary can split a word. The final window is shorter. Within each window the maximum is over all overlapping four-word sequences. These character-based figures cannot be reconstructed from the masked text.
- [Client configuration](environment.json). Settings from the local profile. Effective server parameters, route resolution, weights, stop reason and backend are unknown.
- [Synthetic task outline](synthetic-task.md). An illustrative setup for comparative testing, with no claim of reproducibility.

## Privacy and limits

No raw prompts, source tree, private reasoning blocks, credentials, local paths, tool payloads, screenshots or session identifiers are included. The mapping from labels to words is withheld. The original project's source and conversation are private. No raw SSE, chunk timing, provider request ID, actual prompt token IDs or generation token IDs are available in this dataset. No conclusion about the original model's internal state follows from the text alone.

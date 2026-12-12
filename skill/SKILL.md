---
name: linkroom-muse-translation
description: Translate Linkroom investment-feed units (X/Telegram overseas posts) into Korean via the mini-PC Muse queue/results API, following the server's queue instructions, and handle rejection codes.
---

# Linkroom Muse translation

Use this skill for the Linkroom investment-info feed translation work: fetch untranslated units from the mini-PC, translate them into Korean, and post the results back.

Translation rules themselves are NOT in this skill. The original is the `instructions` field in the server's queue response. Always follow that field exactly. This skill only records the order of work and how to respond to rejections.

## Before you start

- The API token is not in this skill, in any file, or in chat. In a new environment, the user enters it directly through the secure connector setup. See `docs/connector.md` in the repository.
- The mini-PC host is only reachable inside the user's Tailscale network. Funnel stays off. In a new environment, the user approves the new Muse device on Tailscale first.
- Helper code: `linkroom_muse.py` next to this file. It gets the credential from the registered `custom.linkroom-muse` connection. Never put a token in a file, command, chat message, or log.

## Order of work

1. Fetch the queue.

   ```text
   python3 linkroom_muse.py queue
   ```

   If `units` is empty, end the round silently. Do not record a run.

2. Translate every unit's `segments[].text` into Korean, exactly following the `instructions` field in the queue response.

   - Keep every `<sN>...</sN>` wrapper and every `⟦PN⟧` placeholder exactly once, in its original slot.
   - Never invent numbers, and never state a direction (above/below, increase/decrease) the source does not state in words.
   - Translate only parts that have sentences. Name-only listed parts are sent exactly as in the original; the server accepts them. Do not skip them.
   - Emoji/link/name-only cells stay as they are. Do not attach words that are not in the original (링크, 소식, 긴급, 코인, etc.).

3. Read the local rejection record first if one exists (`~/workspace/linkroom-muse-rejected.json`). If a unit was rejected before, apply its recorded fix, except any fix marked superseded.

4. Write the results JSON and post it.

   ```text
   {"recipe":"ko-muse-v1","results":[{"unit_key":"…","translations":[{"id":"0","text":"<s0>…</s0>"}]}],"usage":{"input_tokens":0,"output_tokens":0}}
   python3 linkroom_muse.py results /tmp/muse_results_<run>.json
   ```

   Usage stays `0,0` until a real per-run token count exists. Do not send character-based estimates.

5. Handle rejections. See `docs/rejections.md`. Record each rejected `unit_key` and code in the local rejection record so the next run can fix it. Do not send a chat message for a single rejected batch.

6. Record the run. After every non-empty run, append one JSON line to `~/workspace/linkroom-muse-runs.jsonl`:

   ```json
   {"date":"YYYY-MM-DD","time":"HH:MM","total":N,"accepted_first":N,"rejected":N,"accepted_after_fix":N}
   ```

   Times are KST. If a status space exists, record the same run there too, with an idempotent run key `YYYY-MM-DDTHH:MM`. Record only non-empty runs.

7. Stay silent on success. Only message the user if the queue or results call fails with 401/403 or a non-200 status twice in a row, or if the same unit is rejected in two consecutive runs.

## Limits

- This API only serves the feed translation queue and results. It does not read the homepage, the database, or any other Linkroom menu.
- Existing ready translations from the previous model stay fixed; only new posts use Muse. If Muse fails, items stay pending. There is no automatic fallback to the previous model.
- Do not upload anything to GitHub as part of a translation run.

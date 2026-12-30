## Scenario

Turn the "Work / process methodology (delivery gate)" outline into a cross-project global default gate (`AGENTS.md`), keep the 13 sets from the 70015 L5 recommendation pool (V4-4: 5 sets × 24 cards / V6: 8 sets × 26 cards × 6 rings) as a candidate skeleton library, add a 13-set × variant-card comparison table, and close with a Record loop.

## Steps

1. **Freeze definitions and the acceptance checklist first:** before acting, write the checklist in the conversation or a one-page `.scratch/` file, with "how to verify" for each item; any mid-flight change of definition must be logged (which item, why).
2. First decide "same layer or different layers" (13 sets = delivery-content options, gate = pre-use prerequisite), then run a machine-rubric review: the 20-standard keyword dictionary scores the outline at 2/20 (not the estimated 5–8/20); diversity = distinct source libraries / 6, capped (`lib_n` 12–15), not "13 raw libraries".
3. Global rules contain only general clauses, no batch paths, example IDs or default answers; write only after user confirmation (item 7 "prefer i=28197" was deleted by the user).
4. Derived table: generator `tmp/gen_l5_variant_table.py` → deterministic rerun byte-identical → md5 → push to tablet → remote md5 check; **the stable artifact is `library/lexicon/merged-70015-L5-20261230/13-sets-variant-table-20261230.md`** (`tmp/` may be cleaned); group by V4-4 5 sets / V6 8 sets, mark the J01 hard split and the 28197 tie note.
5. Permanent assertions go inside the existing test function (`test_md_and_verify_script`, no new function; 2026-12-30 snapshot: 68 passed / 69 entries); rerun the full chain: pytest library / verify_70015_l5 / verify_library.
6. Record loop: acceptance ticks (at least 2 independent evidence items) → record outputs → review deviations → upgrade criteria (8 items) → plateau call (state the rubric) → push receipt → three-way decision.

## Criteria

- **Freeze definitions and the acceptance checklist first:** before acting, write the acceptance checklist (with how to verify each item) in the conversation or a one-page `.scratch/` file; any mid-flight change must be logged.
- Each acceptance item needs at least 2 independent evidence items (command + number + MD5); a failed item is marked ✘, not "done".
- Negative tests: tamper with the table's tb rank, the J01 cell and the reverse-index H08 count → assertions must fail.
- State the plateau rubric explicitly: "marginal return stops rising" (sequence 0→2→0→2→1→0; stop when R6 returns 0) and "two consecutive rounds delta < ε (ε=0.5, patience=2)" are not mixed.
- Before pushing: `adb devices` + `adb mdns services`; if the phone is offline, log "not met", never "all pushed".
- The three-way decision is based on "is the weakest ring covered + do the gate's five criteria work", not on a fixed clock.

## Pitfalls

- Hard-coding batch paths and example IDs in the global rule ("prefer i=28197") → expires after the batch updates; deleted by the user.
- Writing an estimated number (5–8/20) into a file → must run the dictionary/JSON rubric.
- Calling diversity 1.0 "13 raw libraries" → actually distinct source libraries / 6, capped; `lib_n` 12–15.
- Saying the 13 sets "have no Record/review ring" → L5 R5 already has the plateau review; what is missing is the post-execution feedback loop (record outputs → review deviations → upgrade criteria).
- Listing J01 under 28197 → J01 is the V4-4/V6 hard split (V4-4 none, V6 all).
- The patch tool normalized two CRLF lines to LF (no content change); line counts from `split("\n")` can differ by 1 from Get-Content.
- A new test function changes 68 to 69 and touches handoff / zip / library registry.

## Boundaries

- The gate only checks whether the pre-action direction is right; it does not replace the library/lexicon artifact standard (`library-standard-v1.md`). Since 2026-12-30, `AGENTS.md` line 55 applies to "all agent work runs this flow by default".
- The 13 sets cover only the L5 Jaccard 0.8 tier (0.75/0.85/0.9 give 6/23/41 sets); variant cards are differences, not scenario labels; the match key is the weakest ring.
- `i=28197` is one tie representative of 64 sets sharing the top score 0.729583 (rank 1 by ascending i), not a unique best.
- "68 passed / 69 entries" is the 2026-12-30 snapshot; later counts follow that day's pytest / verify_library output.
- This card is a five-part distillation only; status is pending; approval belongs to the user.

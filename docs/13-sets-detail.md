# 13 sets from the recommendation pool · detailed breakdown (2026-12-30)

> Source: `recommended` in `merged-70015-L5-20261230.json` (hard gate 159 sets → tie-break order → sequential NMS with Jaccard ≥ 0.8). Read-only derived artifact; does not change 70015/L4/L5.

## 1 · Overview

| Rec. rank | i | Arch | Cards | L4 rank | tb rank | Score | Complete | all5 | std_cov_n | lib_n | rare_n | Cluster (rep + eliminated) | Nearest in 13 |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | 28197 | V4-4 | 24 | 5 | 1 | 0.729583 | 0.9417 | 17 | 12 | 14 | 2 | 24 | i=10701 (0.786) |
| 2 | 34458 | V4-4 | 24 | 15 | 5 | 0.729583 | 0.9417 | 17 | 12 | 14 | 2 | 27 | i=7242 (0.786) |
| 3 | 24687 | V4-4 | 24 | 2 | 7 | 0.729583 | 0.9417 | 17 | 12 | 13 | 2 | 17 | i=5244 (0.786) |
| 4 | 24743 | V4-4 | 24 | 4 | 9 | 0.729583 | 0.9417 | 17 | 12 | 13 | 2 | 17 | i=7242 (0.786) |
| 5 | 46071 | V4-4 | 24 | 30 | 38 | 0.729583 | 0.9417 | 17 | 12 | 12 | 2 | 9 | i=10701 (0.786) |
| 6 | 7242 | V6 | 26 | 219 | 219 | 0.724615 | 0.9385 | 18 | 12 | 14 | 2 | 22 | i=10701 (0.793) |
| 7 | 10701 | V6 | 26 | 221 | 232 | 0.724615 | 0.9385 | 18 | 12 | 13 | 2 | 13 | i=7242 (0.793) |
| 8 | 16967 | V6 | 26 | 232 | 237 | 0.724615 | 0.9385 | 18 | 12 | 13 | 2 | 12 | i=7242 (0.793) |
| 9 | 5244 | V6 | 26 | 359 | 354 | 0.721923 | 0.9308 | 17 | 12 | 15 | 1 | 7 | i=14967 (0.793) |
| 10 | 7164 | V6 | 26 | 365 | 362 | 0.721923 | 0.9308 | 17 | 12 | 14 | 3 | 5 | i=14967 (0.793) |
| 11 | 14967 | V6 | 26 | 389 | 377 | 0.721923 | 0.9308 | 17 | 12 | 14 | 2 | 2 | i=5244 (0.793) |
| 12 | 18450 | V6 | 26 | 399 | 383 | 0.721923 | 0.9308 | 17 | 12 | 14 | 3 | 3 | i=10701 (0.793) |
| 13 | 22767 | V6 | 26 | 414 | 396 | 0.721923 | 0.9308 | 17 | 12 | 14 | 3 | 1 | i=7242 (0.793) |

- The 13 sets cover **36** cards (the full eligible pool covers 45). Pairwise Jaccard among the 13 sets is always < 0.8 (NMS constraint holds).
- Rare cards (freq ≤ 11664, 8 cards): B19, C07, G16, H11, H12, H19, J03, Z12.

## 2 · Card legend

**Shared skeleton**

`B10` Meeting & reporting system · `F06` Pareto frontier (multi-objective) · `G06` Feature-flag rollout & small-batch canary · `H17` Spare parts & maintenance windows (RCM) · `I15` Snapshot / rollback · `R09` Reporting standards (IMRaD / CONSORT / STROBE / PRISMA) · `R15` Grant proposal (Aims / logic model) · `R16` Milestones & risk register · `T11` Pareto frontier (budget–return) · `V07` Constraint-driven innovation · `X03` Bayesian thinking · `X07` 5 Whys / root-cause analysis · `X09` Backward planning (milestones) · `X13` Pre-mortem · `Y18` Piecewise mapping / piecewise function

**Variant cards**

`D01` Three levels of campaign strategy · `C19` Lossy vs. lossless (keep/drop rules) · `H08` FMEA & fault tree analysis (FTA) · `K09` Separating source layer from distilled layer · `F19` Queueing theory / Little's Law · `H07` HAZOP-style risk analysis · `H11` Downtime cost vs. trial-and-error cost · `Z08` Overconfidence / better-than-average · `G16` Heartbeat & health checks (heartbeat/cron) · `V06` Inversion / reverse thinking · `H12` Theory of Constraints bottleneck (TOC) · `Z03` Loss aversion · `Z12` Cognitive dissonance · `C06` Mnemonic acronym · `R17` Ethics review & informed consent · `J03` Bias · `V20` Double diamond / iterative loop (review and repeat) · `X05` Decision tree / expected value · `Z04` Sunk cost fallacy · `G03` Three-dimensional scoring (fit · permission · maintenance) · `J01` Standard error & 95% CI

## 3 · Set profiles

The common standards are abbreviated below: **ISO 31000** (risk), **ISO 56002** (innovation management), **Lean/TPS** (Toyota Production System), **MECE/Pyramid** (Minto), **OKR** (Doerr), **OODA** (Boyd), **PDCA/A3** (Deming), **PMBOK** (PMI), **Scrum/Agile/Kanban**, **Pareto 80/20**, **Checklist** (Gawande), **TOC** (Goldratt), **SCQA** (Minto), **Spaced** (Ebbinghaus).

Ring labels: Trigger, Gather, Process, Verify, Deliver, Record.

### 1. i=28197 (V4-4 · L4 rank 5 · tb rank 1 · rec. rank 1)

- **Score:** score=0.729583; complete=0.9417; all5_n=17/24; std_cov_n=12/20 (std_cov=0.60); eff=0.25; diversity=1.00 (lib_n=14); pred_sum=7.642564; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 23 eliminated; nearest in 13 = i=10701 (Jaccard 0.786).
- **Rare/unique:** rare_n=2 (H11, G16); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, Scrum/Agile/Kanban, Pareto 80/20, Checklist, TOC.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | D01, F06, R16, T11 |
| Gather | 4 | 1.268137 | 3 | 3 | C19, H08, H17, K09 |
| Process | 4 | 1.281437 | 4 | 1 | F19, H07, H11, V07 |
| Verify | 4 | 1.268137 | 3 | 3 | X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, G06, G16, Y18 |

### 2. i=34458 (V4-4 · L4 rank 15 · tb rank 5 · rec. rank 2)

- **Score:** score=0.729583; complete=0.9417; all5_n=17/24; std_cov_n=12/20 (std_cov=0.60); eff=0.25; diversity=1.00 (lib_n=14); pred_sum=7.642564; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 26 eliminated; nearest in 13 = i=7242 (Jaccard 0.786).
- **Rare/unique:** rare_n=2 (H11, H12); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, Pareto 80/20, Checklist, TOC, Spaced.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | D01, F06, R16, T11 |
| Gather | 4 | 1.268137 | 3 | 3 | H08, H17, K09, V06 |
| Process | 4 | 1.281437 | 4 | 1 | H07, H11, H12, V07 |
| Verify | 4 | 1.268137 | 3 | 3 | X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, C06, G06, Y18 |

### 3. i=24687 (V4-4 · L4 rank 2 · tb rank 7 · rec. rank 3)

- **Score:** score=0.729583; complete=0.9417; all5_n=17/24; std_cov_n=12/20 (std_cov=0.60); eff=0.25; diversity=1.00 (lib_n=13); pred_sum=7.642564; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 16 eliminated; nearest in 13 = i=5244 (Jaccard 0.786).
- **Rare/unique:** rare_n=2 (Z12, G16); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, SCQA, Scrum/Agile/Kanban, Pareto 80/20, Checklist.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | D01, F06, R16, T11 |
| Gather | 4 | 1.268137 | 3 | 3 | C19, G03, H08, H17 |
| Process | 4 | 1.281437 | 4 | 1 | F19, V07, Z03, Z12 |
| Verify | 4 | 1.268137 | 3 | 3 | X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, G06, G16, Y18 |

### 4. i=24743 (V4-4 · L4 rank 4 · tb rank 9 · rec. rank 4)

- **Score:** score=0.729583; complete=0.9417; all5_n=17/24; std_cov_n=12/20 (std_cov=0.60); eff=0.25; diversity=1.00 (lib_n=13); pred_sum=7.642564; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 16 eliminated; nearest in 13 = i=7242 (Jaccard 0.786).
- **Rare/unique:** rare_n=2 (H11, H12); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, Scrum/Agile/Kanban, Pareto 80/20, Checklist, TOC.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | D01, F06, R16, T11 |
| Gather | 4 | 1.268137 | 3 | 3 | C19, G03, H08, H17 |
| Process | 4 | 1.281437 | 4 | 1 | H07, H11, H12, V07 |
| Verify | 4 | 1.268137 | 3 | 3 | X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, G06, V20, Y18 |

### 5. i=46071 (V4-4 · L4 rank 30 · tb rank 38 · rec. rank 5)

- **Score:** score=0.729583; complete=0.9417; all5_n=17/24; std_cov_n=12/20 (std_cov=0.60); eff=0.25; diversity=1.00 (lib_n=12); pred_sum=7.642564; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 8 eliminated; nearest in 13 = i=10701 (Jaccard 0.786).
- **Rare/unique:** rare_n=2 (Z12, G16); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, SCQA, Scrum/Agile/Kanban, Pareto 80/20, Checklist.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | F06, R16, R17, T11 |
| Gather | 4 | 1.268137 | 3 | 3 | H08, H17, K09, V06 |
| Process | 4 | 1.281437 | 4 | 1 | F19, V07, Z03, Z12 |
| Verify | 4 | 1.268137 | 3 | 3 | X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, G06, G16, Y18 |

### 6. i=7242 (V6 · L4 rank 219 · tb rank 219 · rec. rank 6)

- **Score:** score=0.724615; complete=0.9385; all5_n=18/26; std_cov_n=12/20 (std_cov=0.60); eff=0.23; diversity=1.00 (lib_n=14); pred_sum=7.643648; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 21 eliminated; nearest in 13 = i=10701 (Jaccard 0.793).
- **Rare/unique:** rare_n=2 (H11, H12); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, Pareto 80/20, Checklist, TOC, Spaced.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | F06, R16, R17, T11 |
| Gather | 5 | 1.268679 | 3 | 3 | C19, G03, H08, H17, K09 |
| Process | 4 | 1.281437 | 4 | 1 | H07, H11, H12, V07 |
| Verify | 5 | 1.268679 | 3 | 3 | J01, X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, C06, G06, Y18 |

### 7. i=10701 (V6 · L4 rank 221 · tb rank 232 · rec. rank 7)

- **Score:** score=0.724615; complete=0.9385; all5_n=18/26; std_cov_n=12/20 (std_cov=0.60); eff=0.23; diversity=1.00 (lib_n=13); pred_sum=7.643648; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 12 eliminated; nearest in 13 = i=7242 (Jaccard 0.793).
- **Rare/unique:** rare_n=2 (H11, G16); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, Scrum/Agile/Kanban, Pareto 80/20, Checklist, TOC.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | F06, R16, R17, T11 |
| Gather | 5 | 1.268679 | 3 | 3 | G03, H08, H17, K09, V06 |
| Process | 4 | 1.281437 | 4 | 1 | F19, H07, H11, V07 |
| Verify | 5 | 1.268679 | 3 | 3 | J01, X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, G06, G16, Y18 |

### 8. i=16967 (V6 · L4 rank 232 · tb rank 237 · rec. rank 8)

- **Score:** score=0.724615; complete=0.9385; all5_n=18/26; std_cov_n=12/20 (std_cov=0.60); eff=0.23; diversity=1.00 (lib_n=13); pred_sum=7.643648; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 11 eliminated; nearest in 13 = i=7242 (Jaccard 0.793).
- **Rare/unique:** rare_n=2 (H11, H12); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, Scrum/Agile/Kanban, Pareto 80/20, Checklist, TOC.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | F06, R16, T11, X05 |
| Gather | 5 | 1.268679 | 3 | 3 | G03, H08, H17, K09, V06 |
| Process | 4 | 1.281437 | 4 | 1 | H07, H11, H12, V07 |
| Verify | 5 | 1.268679 | 3 | 3 | J01, X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, G06, V20, Y18 |

### 9. i=5244 (V6 · L4 rank 359 · tb rank 354 · rec. rank 9)

- **Score:** score=0.721923; complete=0.9308; all5_n=17/26; std_cov_n=12/20 (std_cov=0.60); eff=0.23; diversity=1.00 (lib_n=15); pred_sum=7.643648; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 6 eliminated; nearest in 13 = i=14967 (Jaccard 0.793).
- **Rare/unique:** rare_n=1 (Z12); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, SCQA, Scrum/Agile/Kanban, Pareto 80/20, Checklist, Spaced.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | D01, F06, R16, T11 |
| Gather | 5 | 1.268679 | 3 | 3 | G03, H08, H17, K09, V06 |
| Process | 4 | 1.281437 | 4 | 1 | F19, V07, Z03, Z12 |
| Verify | 5 | 1.268679 | 3 | 3 | J01, X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, C06, G06, Y18 |

### 10. i=7164 (V6 · L4 rank 365 · tb rank 362 · rec. rank 10)

- **Score:** score=0.721923; complete=0.9308; all5_n=17/26; std_cov_n=12/20 (std_cov=0.60); eff=0.23; diversity=1.00 (lib_n=14); pred_sum=7.643648; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 4 eliminated; nearest in 13 = i=14967 (Jaccard 0.793).
- **Rare/unique:** rare_n=3 (Z12, J03, G16); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, SCQA, Scrum/Agile/Kanban, Pareto 80/20, Checklist.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | F06, R16, R17, T11 |
| Gather | 5 | 1.268679 | 3 | 3 | C19, G03, H08, H17, K09 |
| Process | 4 | 1.281437 | 4 | 1 | F19, V07, Z03, Z12 |
| Verify | 5 | 1.268679 | 3 | 3 | J01, J03, X03, X07, X13 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, G06, G16, Y18 |

### 11. i=14967 (V6 · L4 rank 389 · tb rank 377 · rec. rank 11)

- **Score:** score=0.721923; complete=0.9308; all5_n=17/26; std_cov_n=12/20 (std_cov=0.60); eff=0.23; diversity=1.00 (lib_n=14); pred_sum=7.643648; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 1 eliminated; nearest in 13 = i=5244 (Jaccard 0.793).
- **Rare/unique:** rare_n=2 (Z12, G16); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, SCQA, Scrum/Agile/Kanban, Pareto 80/20, Checklist.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | F06, R16, T11, X05 |
| Gather | 5 | 1.268679 | 3 | 3 | C19, G03, H17, K09, V06 |
| Process | 4 | 1.281437 | 4 | 1 | F19, V07, Z03, Z12 |
| Verify | 5 | 1.268679 | 3 | 3 | J01, X03, X07, X13, Z08 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, G06, G16, Y18 |

### 12. i=18450 (V6 · L4 rank 399 · tb rank 383 · rec. rank 12)

- **Score:** score=0.721923; complete=0.9308; all5_n=17/26; std_cov_n=12/20 (std_cov=0.60); eff=0.23; diversity=1.00 (lib_n=14); pred_sum=7.643648; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 2 eliminated; nearest in 13 = i=10701 (Jaccard 0.793).
- **Rare/unique:** rare_n=3 (H11, J03, G16); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, Scrum/Agile/Kanban, Pareto 80/20, Checklist, TOC.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | F06, R16, T11, Z04 |
| Gather | 5 | 1.268679 | 3 | 3 | C19, G03, H08, H17, K09 |
| Process | 4 | 1.281437 | 4 | 1 | F19, H07, H11, V07 |
| Verify | 5 | 1.268679 | 3 | 3 | J01, J03, X03, X07, X13 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, G06, G16, Y18 |

### 13. i=22767 (V6 · L4 rank 414 · tb rank 396 · rec. rank 13)

- **Score:** score=0.721923; complete=0.9308; all5_n=17/26; std_cov_n=12/20 (std_cov=0.60); eff=0.23; diversity=1.00 (lib_n=14); pred_sum=7.643648; std_n_sum=20; pract_sum=11.
- **Cluster:** NMS cluster = 1 representative + 0 eliminated; nearest in 13 = i=7242 (Jaccard 0.793).
- **Rare/unique:** rare_n=3 (H11, H12, J03); 12 universal cards; no card unique to this set within the 13.
- **Standards hit (12/20):** ISO 31000, ISO 56002, Lean/TPS, MECE/Pyramid, OKR, OODA, PDCA/A3, PMBOK, Pareto 80/20, Checklist, TOC, Spaced.
- **Six rings:**

| Ring | Size | pred | std_n | pract | Cards (uid) |
|---|---:|---:|---:|---:|---|
| Trigger | 4 | 1.281437 | 3 | 1 | F06, R16, T11, Z04 |
| Gather | 5 | 1.268679 | 3 | 3 | G03, H08, H17, K09, V06 |
| Process | 4 | 1.281437 | 4 | 1 | H07, H11, H12, V07 |
| Verify | 5 | 1.268679 | 3 | 3 | J01, J03, X03, X07, X13 |
| Deliver | 4 | 1.275279 | 4 | 1 | I15, R09, R15, X09 |
| Record | 4 | 1.268137 | 3 | 2 | B10, C06, G06, Y18 |

## 4 · Card frequency across the 13 sets (appearing ≥ 2 times)

- 13/13: B10, F06, G06, H17, I15, R09, R15, R16, T11, V07, X03, X07, X09, X13, Y18
- 12/13: H08
- 11/13: K09
- 10/13: G03, Z08
- 8/13: F19, H07, H11, J01
- 7/13: C19, G16, V06
- 5/13: D01, H12, Z03, Z12
- 4/13: C06, R17
- 3/13: J03
- 2/13: V20, X05, Z04

## 5 · Usage and boundaries

- The 13 sets are a **representative set**, not 13 mutually independent options; each of the 146 eliminated sets belongs to one representative (Jaccard ≥ 0.8). Changing the threshold (0.75/0.85/0.9) changes the representative count.
- Recommendation rank = tie-break order within the hard-gate pool; L4 rank is still kept (e.g. i=28197 is L4 rank 5). Scores separate tiers only, not quality within the same tier.
- Card names come from the 7-library micro cards; standards hits are approximate keyword matching, not expert labeling (same rubric as L4).
- For human final review: first check whether the six-ring card set fits your scenario, then standards and rare cards; do not look at score alone.

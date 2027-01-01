# Glossary

| Term | Meaning |
|---|---|
| **Six-ring system** | Six rings + independent 7th ring **Eval** |
| **Six rings** | Trigger → Gather → Process → Verify → Deliver → Record |
| **Eval ring** | Independent 7th ring: 22 hard gates + 40-lens penalty score + external blind score + history/regression decision. Trigger-type (event/model-change/stale/weekly/manual) |
| **15+1** | 15 shared skeleton cards + 1 on-demand variant card |
| **G01–G17** | Tool registry entries (one runnable definition per gap), `tools.json` v2.1 |
| **P01–P17** | Sub-protection tasks reported by `protect` (P17 belongs to Eval) |
| **40 lenses / g_core / g_phys** | 40 evaluation lenses; g∈[0,1] residual gap; **manual input** |
| **Penalty model** | S = 10·exp(−(0.6·g_core + 0.4·g_phys)) |
| **Hard / soft gates** | soft gates (ssh unreachable) warn; 3 consecutive soft fails escalate to REGRESS |
| **External blind score** | Fixed 10-item rubric executed on a second host from mirrored artifacts only |
| **Evidence grade** | A measured / B behaviour / C self-assessed |
| **Claims audit** | Checks that numbers in docs match state files |

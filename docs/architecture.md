# Architecture

The pipeline has five stages:

1. **Acquire**: obtain a UniProt spidroin FASTA or use `config/samples.tsv`
   as an offline, metadata-only fallback. No sequence data are fabricated.
2. **Annotate**: compute basic sequence statistics and optional domain results.
3. **Score**: combine codon, repeat, secretion, aggregation, immunogenicity,
   and domain components using configuration weights.
4. **Aggregate**: write tab-separated tables with deterministic ordering.
5. **Report**: generate a component comparison plot.

Design principles:

- Functions in `src/atlas/` are pure except explicit I/O boundaries.
- Raw data are never mutated.
- Scores are deterministic given configuration.
- Scientific claims use the grading rules in `evidence_grading.md`.

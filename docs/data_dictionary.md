# Data Dictionary

## `results/tables/sequence_stats.tsv`

| Column | Type | Range | Meaning |
|---|---|---|---|
| accession | string | - | Sequence record identifier |
| length | integer | >= 0 | Residue or nucleotide length |
| gc | float | 0–1 | GC fraction for nucleotide input |
| ala | float | 0–1 | Alanine fraction |
| gly | float | 0–1 | Glycine fraction |
| repeat | float | 0–1 | Heuristic motif repetition score |

## `results/tables/feasibility_scores.tsv`

| Column | Type | Range | Meaning |
|---|---|---|---|
| accession | string | - | Sequence record identifier |
| codon_adaptation | float | 0–1 | Relative codon-use component |
| repeat_stability | float | 0–1 | Repeat-model component |
| secretion_signal | float | 0–1 | N-terminal secretion hint |
| aggregation_risk | float | 0–1 | Heuristic repeat/aggregation component |
| immunogenicity | float | 0–1 | Heuristic motif-risk component |
| domain_completeness | float | 0–1 | HMMER domain-completeness component |
| composite | float | 0–1 | Weighted feasibility component |

Codon values originate from the Kazusa human codon table:
https://www.kazusa.or.jp/codon/cgi-bin/showcodon.cgi?species=9606
HMMER E-value threshold: TBD.

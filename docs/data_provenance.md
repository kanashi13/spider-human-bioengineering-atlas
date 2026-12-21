# Data Provenance

| Dataset | Source | Retrieval | License / access |
|---|---|---|---|
| Spider/silk protein FASTA | UniProt REST API (`protein_name:spidroin`) | 2026-12-21 | https://www.uniprot.org/help/license |
| Human codon relative adaptiveness | Kazusa Codon Usage Database | 2026-12-21 | https://www.kazusa.or.jp/codon/cgi-bin/showcodon.cgi?species=9606 |
| Local sample metadata | `config/samples.tsv` | Repository-authored | CC-BY-4.0 for this repository |

The live pipeline fetched 1,307 protein records from UniProt on 2026-12-21.
The generated FASTA is ignored by Git and remains at
`data/raw/spidroins.fasta`. Re-run `make run` to refresh it.

No sequence values are fabricated. The FASTA is required for record-specific
sequence statistics and scoring. Evidence grade: B for the UniProt source
and C for derived heuristic scores.

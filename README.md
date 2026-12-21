# Spider-Human Bioengineering Feasibility Atlas

An in-silico feasibility atlas for evaluating whether recombinant spider-silk-like
proteins, spider-sense emulation, and broader human enhancement concepts are
scientifically plausible. It is not a human spinning-silk protocol or an
implementation recipe.

## The Three Questions

- **Can humans produce spider-silk-like proteins?** Recombinant expression is
  documented in heterologous systems; human glandular secretion is not demonstrated.
- **Can a spider sense be emulated?** Mechanosensation can be explored through
  sensors, signal processing, machine learning, and haptics rather than genetics.
- **Is superhuman engineering feasible?** No single gene provides it; analysis
  includes implants, exoskeleton concepts, pharmacology, and engineering limits.

## Current Status

v0.1 reproducible in-silico skeleton. The pipeline downloads real reviewed
and unreviewed spidroin records from UniProt, then computes table and plot
outputs. If network access is unavailable, the pipeline must not substitute
fabricated sequence values; use a local FASTA at `data/raw/spidroins.fasta`.

## Repository Structure

See `docs/architecture.md` for pipeline stages and the repository scaffold for
source, configuration, workflow, tests, and documentation.

## Quickstart

```bash
git clone <url>
cd spider-human-bioengineering-atlas
pip install -e . -r requirements.txt
make lint
make test
snakemake -s workflow/Snakefile --cores 2
```

## Data Provenance

- UniProt: https://www.uniprot.org/
- NCBI: https://www.ncbi.nlm.nih.gov/
- Kazusa codon usage: https://www.kazusa.or.jp/codon/cgi-bin/showcodon.cgi?species=9606

Retrieval and license metadata must be recorded for downloaded datasets.
The sample table in `config/samples.tsv` is metadata only.

## Limitations and Non-Goals

See [`docs/ethics_biosafety.md`](docs/ethics_biosafety.md). The project is
in-silico only and excludes germline editing, synthesis-ready hazardous
sequences, and wet-lab protocols.

## Evidence Grading

See [`docs/evidence_grading.md`](docs/evidence_grading.md). Claims require
citations and A/B/C/D grades.

## Citation

Citation metadata is provided in `CITATION.cff`.

## License

Code is MIT licensed. Documentation and data are CC-BY-4.0.

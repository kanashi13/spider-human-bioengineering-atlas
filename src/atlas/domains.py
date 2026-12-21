"""HMMER domain-table parsing helpers."""

DOMAIN_KEYWORDS = ("Spider_silk_N", "Spider_silk_C", "Spidroin")


def parse_domtblout(path: str) -> list[dict]:
    """Parse target, query, E-value, and score fields from domtblout."""
    domains: list[dict] = []
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            if line.startswith("#") or not line.strip():
                continue
            fields = line.split()
            if len(fields) < 7:
                continue
            domains.append(
                {
                    "target": fields[0],
                    "query": fields[3],
                    "evalue": float(fields[6]),
                    "score": float(fields[7]),
                }
            )
    return domains


def has_spidroin_domains(domains: list[dict], accession: str) -> bool:
    """Return whether a record has a known spidroin-domain query or target."""
    for domain in domains:
        text = f"{domain.get('target', '')} {domain.get('query', '')}"
        if text.lower().find(accession.lower()) >= 0:
            return True
        if any(keyword.lower() in text.lower() for keyword in DOMAIN_KEYWORDS):
            return True
    return False

# Dataset selection (not downloaded)

- EMBER: https://arxiv.org/abs/1804.04637 — original static PE feature corpus of 1.1 million records. Research static classifiers using extracted features; not an EDR benchmark. Review repository terms before reuse.
- SOREL-20M: https://registry.opendata.aws/sorel-20m/ and https://github.com/sophos/SOREL-20M — roughly 20 million file records, metadata, and features. Use only the pre-extracted feature data in future research, after reviewing terms; full-scale ingestion is not appropriate for a 5 GB VM.
- LANL: https://csr.lanl.gov/data/cyber1/ — 58 days of de-identified enterprise logs, approximately 12 GB compressed, with red-team ground truth. Access page requests email and use details; data is released under a public-domain-style waiver. Consider a small authorized subset; labels are incomplete and the data are historical.

The project includes no copies of these datasets. Use publisher access instructions and respect terms. No download is required to reproduce the analytical model.

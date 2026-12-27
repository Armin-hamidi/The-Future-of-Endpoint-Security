# Endpoint Security: EDR, XDR, and the Future of Threat Detection

A comparative, vendor-neutral independent research manuscript on the evolution of enterprise endpoint security, behavioral detection, investigation, cross-domain correlation, and operational constraints.

**Read the paper:** [24-page research paper](paper/research_paper.pdf). The PDF is independently readable; there is no requirement to execute code.

## Research highlights

- AV, EPP, EDR, XDR and MDR capabilities and boundaries.
- Literature on provenance-based detection, malware classifier bias, and SOC alert burden.
- ESET and Kaspersky documentation-based case studies, including ESET's December 2026 consolidation and jurisdictional procurement caveats.
- Five conceptual defensive threat scenarios and MITRE ATT&CK context.
- 32 numbered references with evidence-type labels.
- 53 deterministic sensitivity combinations examining base rates, correlated false alarms, storage, and analyst demand. These are calculations, not measured product results.

![Analytical precision sensitivity](figures/precision.png)

## Evidence and research method

The work is a structured narrative review plus comparative architecture analysis and an analytical sensitivity model. Published figures are transcribed with source IDs in `data/published_evidence.csv`. Model assumptions are in the calculation script and CSV headers. No commercial agent was installed, no live endpoints were tested, and no malware or third-party datasets were downloaded. No universal product detection rate or ranking is claimed. Publication pages, abstracts and documentation were checked; this is not a full-text systematic review or a peer-reviewed paper.

## Repository contents

| Path | Contents |
|---|---|
| `paper/` | PDF and editable manuscript text |
| `data/` | Four model CSVs, published evidence CSV, execution record |
| `figures/` | Three high-resolution analytical charts |
| `src/` | Optional numerical model and PDF-generation script |
| `documentation/` | References, dataset and methodology notes, publication instructions |

## Optional reproduction

Python 3.10+ is sufficient for these lightweight calculations. Install Python from https://www.python.org/downloads/ if needed. From the repository root, run:

```sh
python -m pip install -r requirements.txt
python src/quantitative_analysis.py
python src/build_paper.py
```

The first script regenerates the four analytical CSVs and three charts and checks selected formula values. The second builds the PDF. Lato is used when installed on Linux; otherwise the PDF builder uses standard Helvetica fonts (pagination and symbols may differ). The included PDF was generated and inspected in the original environment. No endpoint privileges, security tools or network connections are needed for the analysis itself. Package installation requires internet access.

## Key conclusion

EDR and XDR expand the information available for defensive decisions; their incremental security value is conditional on telemetry quality, validated analytics, skilled operations and governed response. The study does not establish a universal accuracy uplift over traditional preventive platforms.

## Publication status

Independent research manuscript, December 2026. Not peer reviewed. Before public release, confirm authorship, check primary-source terms and choose a license. No institutional affiliation is asserted. See [publication instructions](documentation/publish.md).

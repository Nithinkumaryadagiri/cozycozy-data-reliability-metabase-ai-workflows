# Data Reliability Monitoring and AI Assisted Analytics Workflows

Synthetic-data learning project built for interview preparation. Industry-style design with validation, metrics, monitoring and documented limitations. No production, employer or personal data is used, and results must not be presented as production outcomes.

## Architecture
```mermaid
flowchart LR
 A[Synthetic source data] --> B[Validation and quality gate] --> C[Feature and metric computation] --> D[Model or decision logic] --> E[Evaluation and monitoring] --> F[Analyst reporting]
```

## What it does
- Built reliability checks for offer, price and booking feeds covering freshness, completeness, duplicate keys, schema drift and price outliers, with severity scoring and owner ready alert summaries for investigation.
- Designed Metabase dashboard metrics for feed health, ranking coverage and conversion by partner, documenting definitions, refresh cadence and caveats so product and marketing teams read the same numbers consistently.
- Prototyped an AI assisted triage workflow classifying incident notes, drafting likely cause summaries and routing follow ups, while keeping human approval before any partner facing message or data correction.

## Technologies
Python, SQL, Metabase, Data Quality, Git

The runnable demo uses only the Python standard library so it executes anywhere. In a production setting the same logic would sit behind pandas and SQL feature tables, scheduled orchestration, dashboarding and alerting, with access controls and data contracts at each boundary.

## Run
```bash
python3 main.py
python3 -m unittest test_main.py
```

## Limitations
Synthetic data cannot prove real world performance. Thresholds, labels and distributions are illustrative and would need validation on representative labelled data, stakeholder review and monitoring for drift before any operational use.

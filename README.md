# Swiggy Care Copilot

## Overview

A reproducible synthetic food-delivery care project for refund-risk prediction, ticket triage,
policy retrieval, conversational tools and an API. All generated data is synthetic.

## Setup

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

## How to reproduce

Run the following commands from the repository root, in order:

```bash
python src/generate_data.py
python -m src.run_part_a
```

## Repository layout

`src/` contains reusable modules and ordered pipeline scripts; `data/raw/` contains the
generator output; `data/processed/` contains derived tables and indexes; `models/` contains
trained artefacts; `docs/` contains numeric reports; `prompts/` contains the static prompt.

## Versions used

See `requirements.txt` for pinned dependencies. The generated report records the Python,
NumPy and pandas versions used to create the committed data.

## Results summary

Pending execution of Parts B-D.

## Model card

Pending completion of the modelling and evaluation reports.

## Monitoring and retraining

Monitor refund rate, delivery-delay distributions, and ticket-category mix. Establish
quantitative retraining triggers from the training baseline and report those triggers here.

## Versioning

Code, reports, and the synthetic generator belong in Git. Large data/model artifacts are
normally tracked with DVC; this exercise commits the generated data and serialized models
so the repository is self-contained. Model reproduction depends on the exact data version,
library versions, split seed, and training configuration—not code alone.

## Responsible AI checklist

To be completed from the audit, modelling, and API reports.

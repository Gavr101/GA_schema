# GA Schema Experiment

This repository contains the source materials for a Python computational experiment comparing a standard genetic algorithm (GA) and a gendered genetic algorithm (GGA) by the number of growing schemata.

The implementation brief is in `plan.md`. The theoretical background is in `GGA_theory.docx`. The script `plot_ref.py` is a visual reference for heatmap styling only.

## Cloud Codex Setup

This repository is prepared for OpenAI Codex cloud work through GitHub.

Recommended Codex cloud setup script:

```bash
pip install -r requirements.txt
```

Codex should read `AGENTS.md` and `plan.md` before implementation work.

## Local Setup

```bash
pip install -r requirements.txt
```

The target experiment command after implementation is:

```bash
python scripts/run_experiment.py
```

The target test command after implementation is:

```bash
pytest
```

## Current Status

This repository currently contains the project brief and reference materials. The experiment package, CLI, tests, and final output pipeline still need to be implemented according to `plan.md`.

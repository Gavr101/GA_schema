# AGENTS.md

## Communication

- Write task planning, progress updates, and final reports to the user in Russian.
- Keep all repository artifacts in English.

## Repository Artifacts

- Use English for code, comments, docstrings, README content, file names, module names, function names, variable names, plot titles, axis labels, legends, and generated figure names.
- Do not introduce Russian text into source code, documentation artifacts, or figure labels.

## Project Context

- Read `plan.md` before making architectural or implementation changes.
- Use `GGA_theory.docx` as theoretical background.
- Use `plot_ref.py` only as a visual reference for heatmap layout, labels, colorbar, colormap, and figure style.
- Do not mechanically copy `plot_ref.py`; transfer only the relevant visual conventions into the new plotting module.

## Expected Stack

- Python 3.11+
- numpy
- pandas
- matplotlib
- scipy
- pyyaml
- pytest

## Verification

- After implementation changes, run:

```bash
pip install -r requirements.txt
python scripts/run_experiment.py
pytest
```

- If the full experiment is too expensive for a quick check, run focused tests first and explain what was not run.

## Cloud Codex Notes

- This repository is intended to work in Codex cloud through GitHub.
- In Codex cloud environments, the setup script can be:

```bash
pip install -r requirements.txt
```

- The agent should rely on this file and `plan.md` for project-specific instructions.

# Band2Clean
overview

## Project Overview
- Manuscript revision package for the Biomedical Signal Processing and Control submission *Band2CleanFormer*.
- Focuses on resolving reviewer feedback with tracked LaTeX edits, updated figures, and a documented response log.

## Directory Structure
- `Band2Clean_org/` – Original Overleaf export kept as reference (no tracked changes).
- `Band2Clean_modify/` – Working LaTeX project; `elsarticle-template-harv.tex` contains highlighted revisions.
- `response to reviewer/` – Markdown responses per reviewer/comment.
- `Source/` – Python utilities for regenerating figures and visualizations (`generate_figure1.py`, `generate_figure8.py`, `generate_denoised_visualization.py`).
- `backup-context.md` – Session log tracking change history, timestamp, and remaining tasks.

## Key Assets
- `Band2Clean_modify/figure1_multistage.png` – Multi-stage workflow graphic replacing Figure 1.
- `Source/img/figure8_eeg_segment.png` – Synthetic EEG comparison used for architecture illustration.
- `Source/img/denoised_eeg_signal.png` – Denoised versus contaminated EEG visualization (pending manuscript insertion).

## Typical Workflow
1. Run `latexmk -pdf elsarticle-template-harv.tex` inside `Band2Clean_modify/` to rebuild the manuscript.
2. Use the scripts in `Source/` to regenerate figures when design tweaks are needed.
3. Record every reviewer-facing change in `response to reviewer/Reviewer1.md` (or the relevant reviewer file).
4. Update `backup-context.md` at session end to keep the change log synchronized.

## Pending Items
- Integrate the denoised EEG visualization into the manuscript (`denoised-figure-tex`).
- Address Reviewer #1 comment 6 (language polishing/proofreading).

# Commented guidance from the earlier draft

For the main step-by-step workflow and where to edit, start with the
[builder’s guide](../GUIDE.md). This folder is historical reference material.

These files preserve the pre-correction code **as comments for study**, as requested.
Every line in each Python reference begins with `#` or is blank: there are no
executable statements, imports, model constructors, training loops or downloads
that Python can run. The active project remains a skeleton with TODO stubs.

Open this folder in Codespaces or local VS Code. Read the `GUIDANCE` comments
before the historical draft in each file. Do not uncomment the files wholesale;
choose your approach and implement it in `src/bird_feeder/` when ready.

| Reference | What to learn or reconsider | Active TODO |
| --- | --- | --- |
| [Data preparation](data_prep_reference.py) | Licensing, attribution, bounded requests, deduplication and split design | `src/bird_feeder/data_prep.py` |
| [Restore data](restore_data_reference.py) | Manifest/hash verification and safe download paths | Data-preparation design |
| [Model option](model_reference.py) | A historical parameter check and classifier-head change | `src/bird_feeder/model.py` |
| [Training and evaluation](training_evaluation_reference.py) | Preprocessing, frozen features, validation and held-out reporting | `src/bird_feeder/train.py`, `evaluate.py` |
| [Prediction](prediction_reference.py) | Offline input processing and closed-set score limitations | Your future inference design |
| [Optional export](export_reference.py) | An earlier ONNX consistency-check idea | Future owner decision, outside the implemented scope |
| [Test ideas](test_design_reference.py) | Assertions to adapt after choosing contracts | `tests/` |
| [Historical dependencies](environment_reference.txt) | Earlier CPU dependency choices, not installed by setup | Your dependency decisions |

## Choices are still yours

MobileNetV2, pretrained weights, framework versions, widths, a 2.5-million-parameter
ceiling, 160px images, split ratios, optimizer settings and ONNX opset 11 appear
only because the previous draft used them. **They are not the current project
configuration or a validated TX2 recommendation.** No architecture is selected in
`configs/project.example.json`, and no ML dependency has been added to active
`requirements.txt`. Verify your TX2 variant and software stack before deciding.
The iPhone SE (2nd generation) remains the intended camera; there was no capture
implementation in the earlier draft to convert into a reference.

The earlier training draft includes evaluation in the same file. Your skeleton
leaves training and evaluation separate so you can design those interfaces. Export
and prediction references are optional study material, not additional implemented
pipeline stages. The historical sources are unpolished drafts with known gaps
called out in the comments; they are not a complete or tested deployment recipe.

## What was actually done before the correction

Local code was drafted for data collection, a model, training, evaluation, prediction
and export. Parameter/output-shape and split checks were run. A licensed-photo
fetch was stopped with 174 local photo files present. No training, fine-tuning,
checkpoint evaluation, model export or target-device benchmarking was performed.
The earlier files and photos remain preserved separately in the task workspace;
they were not committed to the public repository. No trained model exists from
that work.

Only sanitized code text has been brought into this reference folder. The former
region/species configuration, raw API data, photos, observation records and local
environment are excluded. Generic API endpoint URLs and field names illustrate
protocols; no private camera URL, credentials, personal location or real photo
manifest is included. Example `configs/starter.json`, `data/manifest.jsonl` and
`runs/` references inside comments are historical paths, not supplied assets.

## Continue safely

1. Read the root README and `docs/PRIVACY.md` before adapting anything.
2. Decide your task, private data scope and actual hardware budgets.
3. Use the references as ideas; write your chosen implementation into the TODOs.
4. Review licenses and provenance, protect private data, and add meaningful tests.
5. Validate on your own TX2 and iPhone before making performance claims.

No Codespaces setup command, task, notebook, or active stub runs these references.
Opening this folder does not install packages, fetch data or perform model work.

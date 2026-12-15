# Builder's guide: where to go and what to do

This is your working roadmap for the **Jetson TX2 + iPhone SE (2nd generation)**
project. Read it in Codespaces or VS Code alongside the files you edit. It explains
sequence and navigation; it does not select a CNN or implement your pipeline.

The project currently contains setup, placeholders and commented historical
examples. No data collection, training, evaluation, export or camera connection
runs automatically. Complete each stage deliberately before moving on.

## Quick file map

All links below are relative to this guide and work on GitHub.

| If you want to… | Open this file or folder | Its role |
| --- | --- | --- |
| Understand scope and setup | [README](../README.md) | Project overview |
| Open a Codespace | [Devcontainer config](../.devcontainer/devcontainer.json) | Python development environment |
| Open the local VS Code workspace | [Workspace file](../bird-feeder.code-workspace) | Editor workspace |
| See what setup actually does | [Setup script](../scripts/setup.sh) | Version/readiness message only |
| Protect your information | [Privacy rules](PRIVACY.md), [Git ignore rules](../.gitignore) | Public/private boundary |
| Track unfinished decisions | [TODO checklist](TODO.md) | Owner's implementation checklist |
| Plan settings and constraints | [Example configuration](../configs/project.example.json) | Null/empty values are undecided |
| Decide/install dependencies later | [Requirements](../requirements.txt) | Intentionally empty |
| Work on bird data | [Data-preparation stub](../src/bird_feeder/data_prep.py) | Collection, review and split TODO |
| Work on the CNN | [Model stub](../src/bird_feeder/model.py) | Architecture/budget TODO |
| Work on learning | [Training stub](../src/bird_feeder/train.py) | Training procedure TODO |
| Work on validation/results | [Evaluation stub](../src/bird_feeder/evaluate.py) | Metrics/device measurement TODO |
| Work on the iPhone input | [Capture stub](../src/bird_feeder/capture.py) | Private capture integration TODO |
| Study the old draft | [Commented reference index](guidance/README.md) | Historical ideas, not runnable code |
| Plan experiments | [Notebook notes](../notebooks/README.md) | No experiments implemented |
| Plan checks | [Test notes](../tests/README.md) | No pipeline tests implemented |
| Store private inputs locally | [Private data placeholder](../data/private/) | Ignored contents |
| Store future raw/processed data | [Raw](../data/raw/), [processed](../data/processed/) | Ignored contents |
| Store future models/results | [Artifacts](../artifacts/) | Ignored contents |

In VS Code/Codespaces, use **Ctrl+P** (or **Cmd+P**) and type a path such as
`src/bird_feeder/model.py`. Use the Explorer to keep this guide open beside your
chosen stub. A `.py` file under `docs/guidance/` is entirely comments; a `.py` file
under `src/bird_feeder/` is the active TODO you will implement.

## 1. Open the workspace and verify the starting point

**Navigate:** [Devcontainer](../.devcontainer/devcontainer.json),
[setup](../scripts/setup.sh), [README setup](../README.md#open-and-set-up).

Create/open a Codespace from this repository, or open the local workspace in VS
Code. Setup prints Python's version and a readiness message. It does not install
ML packages, fetch images, access a camera or launch a model job. No hosted
Codespace is created just by adding this configuration.

For a local shell with Python and Bash:

```sh
bash scripts/setup.sh
```

**Ready to continue when:** you can navigate the files and explain what setup
runs. Check your Codespaces allowance/idle timeout and stop unused machines.

## 2. Establish the privacy boundary before adding anything

**Navigate:** [Privacy](PRIVACY.md), [ignore rules](../.gitignore),
[environment placeholder](../.env.example).

Keep home/neighborhood details, coordinates, camera footage, credentials, stream
addresses, local IPs and device identifiers out of public files. Use ignored
private storage for environment-specific notes and inputs. Do not replace
`.env.example` with real values. Raw API responses, image metadata and notebook
outputs can reveal information even if the visible content looks harmless.

Before every commit:

```sh
git status --short
git diff --cached --stat
git diff --cached
```

Ignore rules are not access control and do not hide files already tracked. Do
not use `git add -f` to bypass them. Never expose a camera, Jetson, SSH session or
notebook through public forwarding merely to make development easier.

**Ready to continue when:** you know what can be shared and what must stay local.

## 3. Define your task and actual hardware constraints

**Navigate:** [Configuration](../configs/project.example.json),
[hardware checklist](TODO.md#establish-constraints).

Privately record your TX2 variant, available RAM/storage, installed JetPack/L4T,
CUDA/TensorRT/Python, cooling and power arrangement. Do not publish serials or
network details. The TX2 uses a legacy software stack: packages for a modern
Codespace are not automatically compatible with its ARM64 runtime.

Decide whether your first goal is bird presence, species recognition, or both.
Define acceptable latency, RAM use, power draw and an unknown/no-bird policy.
Choose a parameter ceiling only after understanding those constraints; fewer
parameters alone do not guarantee faster inference or lower runtime memory.

The example config deliberately leaves these decisions null or empty. Use a
private local config for any identifying settings, and define its structure
before writing code that consumes it. No config loader exists yet.

**Ready to continue when:** your task and measurable limits are written down,
without treating settings in the old draft as defaults.

## 4. Design data preparation

**Implement later:** [data_prep.py](../src/bird_feeder/data_prep.py).

**Study if useful:** [Data reference](guidance/data_prep_reference.py),
[restore reference](guidance/restore_data_reference.py).

Choose species and coverage yourself. Review iNaturalist API policies, individual
photo licenses and attribution needs before collecting anything. Keep any
installation-specific region private. Define how metadata, filenames, licenses,
labels and splits will be represented and passed to training/evaluation.

Plan bounds/rate handling, duplicate removal, manual image review and class
balance. Split by suitable groups so related observations, sites or frames do not
leak across train/validation/test. Include a plan for local-camera domain shift
and negative/unknown examples where relevant. No photos or manifest are included
in the public skeleton.

Suggested storage roles:

- `data/raw/`: source material kept privately for review.
- `data/processed/`: your derived inputs and metadata, also ignored.
- `data/private/`: local camera footage and sensitive configuration/notes.

**Ready to continue when:** you have chosen the data contract, licensing policy
and evaluation split strategy. Implement collection only when you are ready to
review the resulting data.

## 5. Choose and implement your model

**Implement later:** [model.py](../src/bird_feeder/model.py).

**Study if useful:** [Historical model example](guidance/model_reference.py).

Compare candidate approaches against your task and measured TX2 constraints.
Choose architecture, input size, preprocessing, precision and any pretrained
weights yourself. Review weight provenance and target operator compatibility.
Define how your code checks parameter and memory budgets and reports failures.

The reference mentions MobileNetV2 and earlier numeric settings only because they
were in the pre-correction draft. They are **not selected for this project** and
have not been validated on your device. The active model stub still raises
`NotImplementedError`.

**Ready to continue when:** you can explain your choice and how it satisfies your
budget. No training is needed merely to read or navigate the reference.

## 6. Design dependencies and training

**Implement later:** [train.py](../src/bird_feeder/train.py).

**Navigate:** [requirements](../requirements.txt),
[notebook notes](../notebooks/README.md).

**Study if useful:** [Historical training/evaluation draft](guidance/training_evaluation_reference.py),
[historical environment notes](guidance/environment_reference.txt).

Choose and pin dependencies intentionally. Keep development dependencies separate
from a later TX2 deployment environment. Define your data/model interfaces, seeds,
preprocessing, optimizer policy, checkpoint selection and artifact layout.
Implement training in the stub, rather than uncommenting the old draft wholesale.

Keep validation for model selection and reserve the test set for final evaluation.
Store future checkpoints/results under `artifacts/` or another reviewed ignored
location. Clear notebook outputs and metadata before any public commit.

**Ready to continue when:** the interfaces and training plan are yours and you
have tests for the behavior you intend. The skeleton starts no training job.

## 7. Define evaluation before making claims

**Implement later:** [evaluate.py](../src/bird_feeder/evaluate.py).

**Study if useful:** [Training/evaluation reference](guidance/training_evaluation_reference.py),
[test-design reference](guidance/test_design_reference.py).

Decide what metrics answer your actual task: held-out species performance,
per-class errors, empty-feeder false positives, unseen birds, lighting/weather
changes and capture failures may all matter. A closed-set score is not proof of
bird presence or a calibrated probability.

Define real TX2 measurements for latency, peak memory, sustained temperature and
power. A Codespace result cannot prove target compatibility or throughput. The
historical draft bundled evaluation with training; your active skeleton has a
separate stub so you can design that boundary.

**Ready to continue when:** you have a held-out evaluation plan and know which
claims still need target-device evidence.

## 8. Research and implement the iPhone capture path

**Implement later:** [capture.py](../src/bird_feeder/capture.py).

Start with private offline stills or clips if useful. Research a suitable iOS
capture app/protocol yourself: native RTSP and Linux USB webcam behavior are not
assumed. Check iPhone SE (2nd generation) compatibility, privacy/offline operation,
authentication, codec, power, heating, auto-lock and reconnect behavior.

Keep addresses and credentials in private local configuration. Choose a capture
resolution/rate that fits the decoder and your model pipeline; the phone's maximum
resolution is not automatically the best input. No capture implementation or
camera session exists in the earlier draft.

**Ready to continue when:** you have a private, tested capture method and a clear
interface between frames, preprocessing and your future inference code.

## 9. Consider deployment/export only if and when you choose

**Optional study:** [Export reference](guidance/export_reference.py),
[prediction reference](guidance/prediction_reference.py).

There is no active export or deployment stage. If you later decide to add one,
verify your target stack, operators, precision, class ordering and preprocessing.
A successful CPU export or sample comparison does not validate TensorRT behavior,
accuracy, thermal stability or camera operation on the TX2. Build and test target
artifacts deliberately, and keep unreviewed artifacts/logs private.

## 10. Use the checklist as your working log

Update [docs/TODO.md](TODO.md) as you make decisions and implement stages. Add tests
under `tests/` once their behavior exists. Keep the README short enough to orient
readers; put detailed workflow explanations here and historical ideas in
`docs/guidance/`. Document only redacted decisions/results suitable for a public
repository. Nothing in this guide authorizes automatic collection, model work,
network exposure or publishing private information.


## Optional private coursework reading map

If you retain coursework for personal study, keep its reading map in the ignored
local file `data/private/COURSEWORK_REFERENCE.md`. In Codespaces/VS Code, open that
path with Quick Open after creating or privately transferring the note. It is not
included in a fresh public clone and is not synchronized to a Codespace by Git.
Do not commit personal coursework links, notebook contents, outputs or study data
just to make the map available in the public project. Keep original implementation
choices and course examples distinct; reading a reference does not select a model
or authorize training. Follow the relevant course attribution and reuse terms.

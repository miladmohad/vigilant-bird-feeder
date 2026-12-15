# Vigilant Bird Feeder — project skeleton

A workspace for the owner to build a bird-feeder vision project using an
**NVIDIA Jetson TX2** and an **iPhone SE (2nd generation)** camera. The iPhone
replaces the original AKASO EK7000 hardware plan.

**This is scaffolding only.** It does not choose or implement a CNN, download
weights or bird data, train/fine-tune a model, evaluate a model, export a model,
or connect to a camera. Those decisions and implementations are left to you.

The [commented guidance](docs/guidance/README.md) preserves the earlier local draft
for study. Its Python files contain comments only; model/dependency choices in
those historical examples are not active configuration or a selected solution.

## Follow the builder’s guide

Open [docs/GUIDE.md](docs/GUIDE.md) for the step-by-step roadmap, file navigation
map, decisions to make, and checkpoints for each stage. The commented historical
reference is separate study material; active implementations remain TODOs.

## Open and set up

[Create a Codespace](https://codespaces.new/miladmohad/vigilant-bird-feeder)

Choose this repository's devcontainer from GitHub's **Code → Codespaces** menu.
The configuration uses a Python 3.11 Linux development image and a Python editor
extension. Its setup command prints the Python version and a readiness message;
it does not install ML dependencies or run any project pipeline. No hosted
Codespace is created by committing these files. Creation requires your own
Codespaces permissions and may consume your account allowance or incur usage
charges; choose a modest machine, set an idle timeout and stop it when done.

For local development, open `bird-feeder.code-workspace` in VS Code. You can use
VS Code Dev Containers with the same `.devcontainer` configuration. Otherwise,
with Python 3.11 and Bash installed:

```sh
bash scripts/setup.sh
```

`requirements.txt` is intentionally empty. Choose and pin dependencies when you
design the implementation. The development container is not a Jetson runtime
image; do not copy x86-64 packages onto an ARM64 TX2.

## Layout

```text
.devcontainer/devcontainer.json  Codespaces/Dev Containers setup
bird-feeder.code-workspace      Local VS Code workspace
configs/project.example.json    Generic configuration with undecided fields
src/bird_feeder/data_prep.py    TODO: data collection, review and splits
src/bird_feeder/model.py        TODO: choose and build your CNN
src/bird_feeder/train.py        TODO: training procedure
src/bird_feeder/evaluate.py     TODO: evaluation and target benchmarks
src/bird_feeder/capture.py      TODO: private iPhone capture integration
scripts/setup.sh               Setup message only
requirements.txt               Dependency placeholder
notebooks/                     TODO: your experiments; clear outputs before push
tests/                         TODO: tests for your chosen implementation
data/raw/                      Ignored raw data
data/processed/               Ignored derived data
data/private/                 Ignored camera/private inputs
artifacts/                     Ignored models and results
docs/GUIDE.md                  Step-by-step builder guide and file map
docs/guidance/                 Comment-only historical reference and caveats
docs/TODO.md                   Detailed owner implementation checklist
docs/PRIVACY.md                Public/private boundary
```

The Python entry points deliberately raise `NotImplementedError`. They do not
pretend to train, prepare data or produce results. Null/empty fields in
`configs/project.example.json` mean **not decided**, not runtime defaults.
Create a private local config for any identifying or environment-specific values.

## TX2 and iPhone constraints to investigate

- **Identify your exact TX2 variant first.** CPU/GPU share memory; available RAM,
  decoder buffers, activation memory and runtime workspace all matter in addition
  to the number of model parameters. No parameter budget or architecture is chosen
  by this scaffold. Establish limits before selecting a model.
- **Check your installed software stack.** TX2 uses the legacy JetPack 4.x family;
  guides for newer Jetson boards and JetPack generations may not apply. Record
  JetPack/L4T, CUDA, TensorRT and Python versions before choosing dependencies or
  export operators. [NVIDIA JetPack archive](https://developer.nvidia.com/embedded/jetpack-archive).
- **Measure performance on the actual device.** Decide input size, sampling rate,
  precision and acceptable latency based on RAM, power, thermals and sustained
  operation. Codespaces CPU behavior is not a TX2 deployment benchmark.
- **The iPhone SE 2 is the planned capture device, not an integrated webcam.**
  Research an appropriate offline or authenticated LAN capture workflow. Do not
  assume Linux USB webcam or native RTSP support. Verify app compatibility,
  privacy, codec, power and reconnect behavior before implementing capture.
- **Define the task yourself.** Species recognition, bird/no-bird detection and
  unknown-species handling need different data/evaluation choices. A closed-set
  classifier's confidence alone would not prove a bird is present.

## Data preparation TODO

[iNaturalist API documentation](https://api.inaturalist.org/v1/docs/) is a starting
reference for a future collection workflow. This public skeleton includes no
fetched images, observations, attribution manifest, selected species or location.

Before writing the data-prep stub, choose the species and geographic coverage,
review access/rate policies, define acceptable **individual photo** licenses,
plan creator attribution, set collection bounds, and define leakage-aware splits.
Use coarse examples in public documentation rather than an installation location.
Store raw/private inputs under ignored folders. Review labels, duplicates,
class balance and local-camera domain shift. Decide what negative/unknown images
are needed before designing evaluation. See the checklist for remaining steps.

## Study the earlier draft

Start with [docs/guidance/README.md](docs/guidance/README.md) in Codespaces. It maps
commented data-prep, model, training/evaluation, prediction, export and test ideas
to the current TODOs, explains unchosen historical settings, and records what was
and was not run. The previous data/configuration is excluded. Active entry points
still raise `NotImplementedError`; setup still performs no ML work.

## What you implement next

1. Fill in hardware constraints and define the task privately.
2. Choose data scope, licensing and split strategy; implement `data_prep.py`.
3. Set your parameter/memory/latency budgets and choose a CNN in `model.py`.
4. Select dependencies and implement `train.py` only when you are ready.
5. Implement held-out evaluation and real TX2 measurements in `evaluate.py`.
6. Research and implement the iPhone capture path in `capture.py`.
7. Decide on any later deployment/export workflow yourself; none is provided.

The full checklist is in [docs/TODO.md](docs/TODO.md). This README documents the
scope, setup, constraints and adaptation points so other builders can make their
own choices without your hardware, accounts or private configuration.

## Privacy comes first

This repository is public. Never commit home/neighborhood details, coordinates,
private camera images/video, identifying backgrounds, GPS/EXIF, camera stream
addresses, network details, account tokens, device serials or Wi-Fi credentials.
No private location, credentials or personal camera data is included here.

The ignored data/artifact directories are placeholders, not secure storage.
Git ignore does not protect already-tracked files. Review staged changes before
pushing. Notebook outputs and metadata require the same review as code. Keep
camera/Jetson/notebook services off the public internet; no public port forwarding
or camera connection is configured. Read [docs/PRIVACY.md](docs/PRIVACY.md).

## Validation of the skeleton

Only syntax/configuration/setup checks apply at this stage:

```sh
python -m compileall -q src
python -m json.tool .devcontainer/devcontainer.json >/dev/null
python -m json.tool configs/project.example.json >/dev/null
bash scripts/setup.sh
```

These checks do not establish model accuracy, device compatibility, camera access
or deployment readiness. Tests are intentionally left as TODOs until you define
what each implementation should do. Repository description/settings changes may
require separate GitHub administration permissions; the README is the current
hardware and scope reference.

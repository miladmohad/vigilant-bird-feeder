# Owner's implementation checklist

Use the [builder’s guide](GUIDE.md) for the sequence and file-navigation map.

Every item is intentionally open. This scaffold makes no CNN or dataset choices.
Optional [commented historical guidance](guidance/README.md) provides ideas only;
it is not an implementation or a decision to use the earlier model.

## Establish constraints

- [ ] Identify the TX2 variant, available RAM, storage, power mode and cooling.
- [ ] Record installed JetPack/L4T, Python, CUDA and TensorRT versions privately.
- [ ] Establish total parameter, memory, latency and power budgets from measurements.
- [ ] Decide whether the goal is bird presence, species recognition, or both.
- [ ] Choose an iPhone SE 2 capture approach and verify compatibility privately.

## Data preparation (`src/bird_feeder/data_prep.py`)

- [ ] Choose species and geographical coverage without publishing the installation location.
- [ ] Review iNaturalist access policies and individual photo licenses.
- [ ] Define an attribution manifest without observation coordinates or private identifiers.
- [ ] Implement a bounded, paced fetcher only after deciding the collection scope.
- [ ] Review labels, ambiguous images, duplicates, backgrounds and class balance.
- [ ] Define train/validation/test grouping to prevent observation/site/time leakage.
- [ ] Plan private local feeder data and negatives to measure domain shift.

## Model (`src/bird_feeder/model.py`)

- [ ] Select the architecture yourself; none is supplied or endorsed by this scaffold.
- [ ] Decide pretrained versus scratch and review any weight provenance/terms.
- [ ] Define input preprocessing, shape, parameter checks and runtime memory limits.
- [ ] Verify chosen operators and precision against the actual TX2 software stack.

## Training (`src/bird_feeder/train.py`)

- [ ] Select/pin framework dependencies separately for development and target hardware.
- [ ] Implement seeds, configuration snapshots, training and validation.
- [ ] Keep private datasets and model artifacts in ignored storage.
- [ ] Define checkpoint selection without tuning repeatedly against the test set.

## Evaluation (`src/bird_feeder/evaluate.py`)

- [ ] Choose metrics, held-out splits, per-class reporting and unknown/no-bird behavior.
- [ ] Test empty feeders, unseen species and changing lighting/weather.
- [ ] Measure real-device latency, RAM, power and thermal stability.
- [ ] Decide whether any export/deployment path is needed, then implement it yourself.
- [ ] Review and redact outputs before publishing results.

## Capture (`src/bird_feeder/capture.py`)

- [ ] Start with private offline stills or clips; avoid uploading household footage.
- [ ] Research an iOS-compatible local capture option; USB webcam support is not assumed.
- [ ] Keep addresses, authentication and Wi-Fi details in private local config.
- [ ] Confirm power, overheating, auto-lock and reconnect behavior.
- [ ] Keep camera, Jetson and development services off the public internet.

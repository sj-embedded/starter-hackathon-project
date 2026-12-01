# SpectraRescue
### Autonomous calibration and recovery research prototype for photon-counting detectors

**SpectraRescue investigates whether a detector can identify measurement drift, recalibrate itself from known reference lines, and independently verify that its measurements have improved.**

> **Status:** Early research prototype. Stage 1 uses synthetic detector data. It is not validated for clinical, industrial, or safety-critical use.

## Why this project

Photon-counting detectors register individual photon events and estimate their energies. Their measurements can be affected by energy-threshold drift, charge sharing, pulse pile-up, dead time and inactive pixels. These effects can distort the resulting spectrum.

SpectraRescue is a closed-loop engineering workflow:

1. Generate or ingest detector measurements.
2. Detect abnormal calibration behaviour.
3. Select a documented diagnostic workflow.
4. Run numerical calibration and correction tools.
5. Compare corrected measurements against independent reference data.
6. Export calibration results and verification evidence.

The goal is not another AI chatbot that gives advice. The goal is a reproducible system that performs and verifies a correction.

## Connection to prior detector R&D

The project builds on prior R&D evaluating photon-counting detector camera technologies, including **Medipix, Hexitec, Dectris Eiger and LINDA**. That work compared spatial resolution, energy resolution, sensitivity, count-rate performance, cost and technical suitability.

SpectraRescue takes the next research step: moving from comparing detector capabilities to investigating how detector measurement quality can be monitored, calibrated, corrected and verified. The prior work was technology evaluation and reporting; it is not represented as detector fabrication or hands-on operation.

## Stage 1 prototype

The first experiment focuses on **per-pixel energy calibration drift**:

- Simulate a pixelated detector and known calibration-line energies.
- Inject pixel-specific gain and offset drift into measured channel values.
- Estimate each pixel's calibration using known reference lines.
- Correct an independent set of test events.
- Compare energy error before and after correction using ground-truth values.

This controlled experiment establishes the calibration and verification pipeline before adding more complex effects such as charge sharing, pile-up and dead time.

## Quick start

Requires Python 3.10 or later.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
pip install -e .
python -m spectrarescue
```

## Architecture

- **Detector simulator:** generates reproducible synthetic calibration and test events.
- **Fault injector:** introduces known, controlled calibration drift.
- **Calibration engine:** estimates per-pixel channel-to-energy mappings.
- **Verification engine:** measures error against independent ground truth.
- **Gemma orchestration (planned):** interprets detector documentation and test results, selects among approved workflows, and invokes tools. Gemma will not invent calibration coefficients or directly control safety-critical hardware.

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/SENSTECH_CONNECTION.md](docs/SENSTECH_CONNECTION.md).

## Research integrity

- Synthetic results are labelled as simulation results.
- Performance claims are reported only when produced by repeatable tests.
- Existing detector calibration and correction research will be acknowledged.
- Real detector integration requires supported hardware, data formats and independent validation.

## Roadmap

- [x] Define the detector-recovery problem and staged scope.
- [x] Create Stage 1 synthetic per-pixel calibration drift and correction pipeline.
- [ ] Add repeatable tests and visualisation.
- [ ] Add multiple fault models and fault classification.
- [ ] Add Gemma tool orchestration with constrained, validated actions.
- [ ] Evaluate on suitable public or partner-provided detector data.
- [ ] Investigate integration with a supported Medipix/Timepix-style platform.

## Hackathon

Built for **Build with Gemma: 305 CodeFest — December 2026**.

This is a research demonstration, not a certified detector calibration product.

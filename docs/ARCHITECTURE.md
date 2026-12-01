# SpectraRescue architecture

## Closed-loop design

```text
Synthetic / imported detector data
              |
              v
      Quality assessment
              |
              v
    Approved diagnostic workflow
              |
              v
     Numerical calibration engine
              |
              v
       Independent verification
              |
       +------+------+
       |             |
      PASS          FAIL
       |             |
 Export result   Preserve evidence,
 + metrics       reject calibration
```

## Stage 1: calibration drift

Each pixel has a channel-to-energy relationship:

`E = gain[p] * channel + offset[p]`

The simulator injects a known gain and offset deviation per pixel. Calibration observations are generated for known reference-line energies. The engine estimates gain and offset with least squares, then applies the fitted mapping to a separate test-event set.

The test set is independent of the calibration observations. The simulator retains true event energies only for evaluation; a real detector would not provide that ground truth during normal operation.

## Gemma's bounded role (planned)

Gemma can:
- Read supplied detector manuals and calibration procedures.
- Summarise quality-control results.
- Select an approved workflow from a fixed tool catalogue.
- Call the simulator, calibration and verification tools.
- Explain why a run passed or failed using returned measurements.

Gemma cannot:
- Create unverified calibration coefficients.
- Override numerical validation.
- silently mark a failed calibration as successful.
- Directly actuate physical detector hardware.

## Future fault models

1. Threshold/gain/offset drift.
2. Inactive or anomalous pixels.
3. Charge sharing and event migration between neighbouring pixels.
4. Pulse pile-up and count-rate-dependent spectral distortion.
5. Dead-time effects.

Each model must have a clear physical assumption, controllable injection parameters, and an independently measurable correction outcome before it is included in the demo.

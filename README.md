# Baby Sammy — Synthetic MEP Waveform Dataset Preview

A small synthetic dataset for inspecting waveform tracing through crossings in motor evoked potential–inspired screenshots. Each of 20 newly generated scenes has matched RGB and grayscale images of the same bilateral 12-band display.

![Full-screen synthetic examples](figures/representative_samples.png)

## Files

- `dataset/rgb/` and `dataset/grayscale/` contain 20 PNGs each. Match files by scene ID.
- `dataset/ground_truth/` contains the reference coordinates and waveform identities. Each JSON file applies to both renderings.
- `figures/reconstruction_examples.png` shows actual frozen-model outputs alongside the reference traces on two illustrative examples. The inference used supplied starting band rectangles.
- [Dataset card](dataset_card.md) describes the labels, selection and limitations.
- [Citation metadata](CITATION.cff) credits Evoked.

This is a public-facing research preview. The conference results were measured on separate held-out sets.

[Licence](LICENSE) · CC BY 4.0

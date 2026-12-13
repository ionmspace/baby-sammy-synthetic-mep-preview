# Baby Sammy — Synthetic MEP Waveform Dataset Preview

Companion examples for *Connecting the Dots: Geometry-Guided Reconstruction of Electrophysiological Waveforms from Static Images* (AI4Life, abstract #14).

Explore how a waveform can cross another trace, extend beyond a proposed crop or disappear briefly. Each of the **20 synthetic scenes** has an RGB image and a grayscale image of the same 12 muscle bands. Both images share one set of reference coordinates for the baseline and current waveforms.

**Study scope.** These newly generated examples illustrate the tasks in the abstract. The blind evaluation of crop refinement used 1,000 separate scenes (7,256 band views). The blind tracing evaluation used a separate set of 20,000 images. Neither evaluation set is in this repository. The preview alone cannot reproduce the reported performance.

## Follow one example

Open [scene 13 in RGB](dataset/rgb/preview-13.png), [the grayscale rendering](dataset/grayscale/preview-13.png) and [the shared reference](dataset/ground_truth/preview-13.json). In the left gastrocnemius band (`left-5`), the proposed rectangle excludes one baseline point and two current points. The full visible reference heights are 121 and 133 pixels, respectively. Cropping too tightly can remove an extremum.

[Reference measurements](dataset/reference_measurements.csv) lists 480 traces. Each row represents one trace shared across both renderings. The heights are calculated from reference coordinates in pixels. They are neither model predictions nor calibrated voltages.

![Four themes, each shown in RGB and grayscale](figures/representative_samples.png)

## Reconstruction examples

[Reference traces and frozen-model predictions](figures/reconstruction_examples.png) show two illustrative cases, including errors. The models received starting band rectangles. The [dataset card](dataset_card.md) explains the selection, annotations and measurement conventions.

## Check the preview

With Python 3.10 or later and Pillow installed, run `python verify_preview.py` from this directory to check the files and reproduce the measurement table in memory. Use `python verify_preview.py --write` to regenerate the CSV.

[How to cite](CITATION.cff) · [CC BY 4.0 licence](LICENSE) · Evoked

# Dataset card

## Purpose and composition

The preview illustrates waveform identity, crop clipping and missing ink in screenshot digitisation. It contains 20 fresh synthetic geometry scenes with 12 muscle bands and two roles per band. Each scene has one RGB and one grayscale view, giving 40 PNGs and 20 shared JSON references. There are five scenes per theme: separated pairs, polyphasic overlap, crop-boundary excursions, and faint or missing segments. Scene identifiers and rendering seeds were created for this preview.

## Reference geometry

Coordinates are native image pixels with top-left origin and positive y down. Images are 1080 × 918 pixels. Each band's starting crop uses half-open bounds in `[x0, y0, x1, y1]` order. The two arrays `baseline` and `current` are the reference roles. Coordinates in `points` are ordered left to right and stored as `[x, y, visibility]`. Visibility can be `visible`, `faint`, `missing`, or `clipped`. The latent geometry of missing or clipped points is recorded for analysis. Use visible and faint points when evaluating reconstruction of observed ink. The views share identical geometry. Pixel coordinates have no physiological calibration.

## Examples and limitations

The reconstruction figure uses actual predictions from frozen models with supplied starting band rectangles. It shows the lower- and higher-error examples among eight candidate band views selected for illustration. It does not estimate aggregate performance. The synthetic generator simplifies waveform morphology, image artefacts and device layouts. This release is for research and demonstration. Clinical validity and reconstruction accuracy on independently annotated recordings remain to be evaluated.

# Dataset card

## Relationship to the study

This synthetic teaching set accompanies AI4Life abstract #14, *Connecting the Dots: Geometry-Guided Reconstruction of Electrophysiological Waveforms from Static Images*. The 20 scenes illustrate localisation, directional tracing, overlap and pixel-based peak-to-peak measurement. They were generated separately from the two blind evaluations.

The abstract reports two component evaluations. The crop evaluation started with supplied rectangles and counted complete target pairs free of neighbouring waveform ink. The tracing evaluation scored positions, waveform height and complete trajectories against separate references. In this preview, a point outside a supplied crop signals potential truncation. Counting these points does not reproduce the study's pixel-mask test for complete, clean crops. The preview has no model outputs for cohort-wide scoring, no clinical recordings and no voltage or time calibration.

## Composition

There are 40 PNGs and 20 JSON files. Each bilateral scene contains six muscle bands per side and two traces per band. This yields 240 distinct bands, 480 band views across both renderings and 480 distinct traces. The two views share geometry and must stay together in any split.

| Scene IDs | Theme in JSON | What to look for |
|---|---|---|
| 01–05 | `separated` | Generally separated pairs. In 19 of 60 bands, the two centrelines still reverse vertical order. |
| 06–10 | `polyphasic_overlap` | Multiple peaks and troughs with overlapping trajectories. |
| 11–15 | `crop_boundary` | Check the supplied bounds. Five traces in scenes 13–15 extend outside them. Scenes 11–12 have no observed centreline points outside their crops. |
| 16–20 | `faint_or_missing` | Faint ink and gaps. Missing samples retain latent coordinates. |

Theme names describe scene design. They do not certify the presence or absence of an event in each band.

## Annotation format

Images are 1,080 × 918 pixels. The origin is the upper left, x increases rightwards and y increases downwards. The grayscale PNGs have equal red, green and blue channels. Each file in `dataset/ground_truth/` describes both PNGs with the same scene ID.

- `bands[].initial_crop` is a supplied rectangle in half-open order `[x0, y0, x1, y1]`. Include x0 and y0, exclude x1 and y1.
- Each element of `bands[].traces` contains a `role` of `baseline` or `current` and a left-to-right list of `points` stored as `[x, y, visibility]`. Role identifies a waveform, independent of which line is higher.
- The release has 234,990 visible points, 360 faint points and 330 missing points. The schema also allows `clipped`, but no points carry that flag here. A visible point outside an initial crop remains visible on the full image.

## Reference measurements

[The CSV](dataset/reference_measurements.csv) uses one row per scene, band and role. The measurements use only `visible` and `faint` samples across the full image. A hidden peak cannot be recovered from these measurements alone.

- `observed_points` counts eligible samples. `outside_initial_crop` counts those outside the supplied rectangle.
- `order_reversal_in_pair` equals 1 when baseline minus current y takes both positive and negative values at jointly observed columns. This describes the pair and is repeated for both roles. It does not locate a crossing or resolve an occlusion.
- `top_x, top_y` and `bottom_x, bottom_y` locate the smallest and largest observed y. Ties use the leftmost x. `reference_height_px` equals `bottom_y - top_y`. The result includes all observed parts of the trace, with no physiological response window.

## Limitations

The [reconstruction figure](figures/reconstruction_examples.png) shows lower- and higher-error frozen-model examples selected from eight candidate band views, with starting rectangles supplied. The selection is illustrative and cannot establish average accuracy or a colour effect. The generator simplifies morphology, artefacts and display layouts. Validation on independently annotated recordings remains necessary.

The verifier checks the preview schema, image dimensions, paired rendering modes, reference ordering, foreground brightness at visible coordinates and CSV consistency. It cannot establish the correct identity of overlapping pixels or validate the withheld experiments.

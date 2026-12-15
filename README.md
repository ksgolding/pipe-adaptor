# Pipe adaptor

Make a round adaptor for a tool, vacuum or dust collection hose in OpenSCAD. Choose how each end fits and enter one diameter. The model builds the wall inward or outward so the surface that touches your part stays at the size you entered.

- **Print the Bosch RA1181 adaptor** with the [STL and matching settings](#bosch-ra1181-to-4-inch-hose-downloads).
- **Make your own** by opening [pipe-adaptor.scad](pipe-adaptor.scad) in OpenSCAD and following [Measure and print](#measure-and-print).
- **Find a starting size** in the [dimension reference](docs/reference.md), then compare nearby sizes with the [Fit Gauge](#quick-print-sizing-gauge).

![Default adaptor with a straight sleeve at each end and a tapered transition](docs/adaptor-transparent.png)

## Choose the fit

**Source** is where air flows from, usually the tool. **Destination** is where it flows to, usually a hose. Each has two controls, **Pipe Fit** and **Pipe Diameter**. All lengths are in millimetres.

| Pipe Fit | Where the adaptor goes | Enter as Pipe Diameter | With a 50 mm diameter and 3 mm wall |
| --- | --- | --- | --- |
| **Inner** | Inside the pipe or hose | Measure the pipe's inner diameter (ID). This fixes the adaptor's outside diameter (OD). | 50 mm OD, 44 mm ID |
| **Outer** | Around the pipe or port | Measure the pipe's outer diameter (OD). This fixes the adaptor's bore (ID). | 56 mm OD, 50 mm ID |

The default **Source** uses **Outer** at **46.6 mm** as an example. The default **Destination** uses the 4-inch hose setting below.

## Confirmed measurements

The project owner confirmed these settings. To connect the router table to the hose, use the Bosch row for **Source** and the hose row for **Destination**.

| Connection | Pipe Fit | Pipe Diameter (mm) | How it fits |
| --- | --- | ---: | --- |
| Bosch RA1181 Benchtop Router Table | **Inner** | **57.75** | The adaptor slides inside the table's dust port. |
| 4-inch dust collection hose | **Inner** | **101.6** | The adaptor slides inside the hose. |

With **Inner** fit, Pipe Diameter fixes the adaptor's OD. At the default **Wall Thickness** of **3 mm**, the calculated bore is **51.75 mm** at the Bosch end and **95.6 mm** at the hose end. Check both connections with test pieces before printing the full adaptor.

[Share a confirmed measurement](CONTRIBUTING.md) with the exact connection, Pipe Fit, Pipe Diameter, Wall Thickness and how the printed part fit.

### Bosch RA1181 to 4-inch hose downloads

- [Download the adaptor STL](https://github.com/ksgolding/pipe-adaptor/raw/5e700ca464e9086aa6e32aba5d22d08b98bae7d0/BOSCH%20Router%20Table%20adaptor.stl) to open directly in your slicer.
- [Download the OpenSCAD settings (JSON)](https://github.com/ksgolding/pipe-adaptor/raw/5e700ca464e9086aa6e32aba5d22d08b98bae7d0/pipe-adaptor.json) and [matching model (SCAD)](https://github.com/ksgolding/pipe-adaptor/raw/5e700ca464e9086aa6e32aba5d22d08b98bae7d0/pipe-adaptor.scad) to customize the adaptor.

Save `pipe-adaptor.json` and `pipe-adaptor.scad` in the same folder. Open the SCAD file in OpenSCAD and select **New set 1** in the Customizer. The saved build uses the two Inner fits above, 26 mm of straight engagement at each end, a 3 mm wall and 160 render segments. The model's default Source is different, so check that it shows **Inner 57.75 mm** before exporting.

## Measure and print

1. Measure the straight part of each connection with calipers in two directions and at several depths. Check how far the adaptor can slide on. Published hose sizes can differ from the cuff you have.
2. Open the SCAD file and show the Customizer. Set both fits and diameters. Under **Print settings**, set **Source Length** and **Destination Length** to the straight engagement you need. Both default to 26 mm. Save your own settings as a new parameter set to keep the Bosch example available.
3. If you're unsure of a diameter, try the [quick-print sizing gauge](#quick-print-sizing-gauge) first. To check the full engagement depth, choose **Both test pieces** under **Output Mode**. Render with F6 and export as STL. Source is on the left and Destination on the right. You can also print either end alone.
4. Check the fit beyond the chamfer. If it is too tight, decrease Pipe Diameter for Inner or increase it for Outer. The model adds no clearance. If the fit is loose, adjust in the opposite direction.
5. Select **Full adaptor**, render and export. The larger printed OD faces down. Source faces down when the ODs match.

The model makes straight round sleeves. Check for steps, threads, locking tabs or tapers before printing. See the [workshop photo](Print2.png) for a connection in use.

## Quick-print sizing gauge

Compare several nearby diameters in one print. Each short ring has its **Pipe Diameter** in millimetres engraved on the tab. For **Inner**, the number is the ring's outside diameter. For **Outer**, it's the bore.

**Need a starting diameter?** Look up your [vacuum or hose](docs/reference.md#vacuum-and-hose-connections) or [tool and supplied adapter](docs/reference.md#tool-connections). The [gauge size guide](docs/reference.md#fit-gauge-starting-sizes) groups the full list by diameter and shows the range covered by five rings. Measure the actual connection whenever possible, especially if the published size describes a hose family.

![Five Bosch sizing rings with engraved tabs, from 57.25 to 58.25 mm](docs/fit-gauge.png)

1. Set **Pipe Fit** and **Pipe Diameter** on the end you want to test. For the Bosch RA1181, set **Source** to **Inner** and **57.75 mm**.
2. Under **Print settings**, choose **Fit Gauge** in **Output Mode**. Keep the same **Wall Thickness**, **Lead In** and **Render Segments** you plan to use for the adaptor.
3. Open **Fit Gauge** and choose **Source** or **Destination** under **Gauge End**. For the Bosch example, leave **Source** selected.
4. Render with **F6**, export the STL and check the layout in your slicer. Print with the tabs flat on the bed, using the same material and slicer settings as the adaptor. If the rings exceed the bed, reduce **Gauge Count** or split the STL into objects and print in batches.
5. Try the chamfered end of each ring first. For **Inner**, start with the smallest ring. For **Outer**, start with the largest. Look for a snug fit that slides on without forcing it. Stop before the tab touches the part.
6. Enter the winning number as **Pipe Diameter** on the same end. Switch **Output Mode** to **Source test piece** or **Destination test piece** to check the full depth and final print orientation. Once it fits, select **Full adaptor**.

| Fit Gauge setting | Default | What it changes |
| --- | --- | --- |
| Gauge End | Source | Selects the end whose fit and diameter the rings use. |
| Gauge Count | 5 | Choose 1, 3, 5, 7 or 9 rings. One prints only the entered diameter. |
| Gauge Step | 0.25 mm | Difference in diameter between adjacent rings. |
| Gauge Height | 8 mm | Total ring height, including the lead-in. |

The [Bosch RA1181 fit gauge example](#examples) produces **57.25, 57.50, 57.75, 58.00 and 58.25 mm**. If the best fit is at the edge of the range, centre the next print on that size. For a finer comparison, try a **0.10 mm** step.

## Settings and dimensions

![Source and Destination lengths, transition angle, transition length and overall height](docs/dimensions.svg)

**Transition Length** defaults to 0 for automatic sizing. The height of the taper is half the difference between the printed ODs divided by the tangent of **Transition Angle**, measured from vertical. At the default angle of about 26.565 degrees, the taper height equals the OD difference. Matching ODs produce a straight coupler.

![Inner holds the printed OD fixed. Outer holds the printed ID fixed.](docs/connection-dimensions.svg)

**Wall Thickness** is radial, so a 3 mm wall takes up 6 mm across the diameter. For Inner the entered size must exceed twice the wall thickness. For Outer the wall grows away from the bore.

![Wall thickness and the two 45-degree chamfers at each mouth](docs/lead-in-dimensions.svg)

**Lead In** adds 0.6 mm at each mouth by default. Set it to zero to disable both chamfers or keep it below half the wall thickness. **Preview Segments** (60) and **Render Segments** (120) control the smoothness of the circles in preview and export.

## Examples

To load the [saved Customizer examples](docs/examples.json), copy `pipe-adaptor.scad` and `docs/examples.json` into a separate folder. Rename the copy of `examples.json` to `pipe-adaptor.json`. Open the copied SCAD file and choose **Bosch RA1181 fit gauge** or either adaptor below. This keeps the original Bosch adaptor settings intact.

All three examples use a 3 mm wall. The dimensions below are calculated. Check your own parts before printing.

| 40 mm port to 4-inch hose | Two ports with outside diameters of 32 and 50 mm |
| --- | --- |
| ![Outer source and Inner destination](docs/port-to-4-inch.png) | ![Two Outer sleeves](docs/two-outer-fits.png) |
| Source **Outer 40** gives a 40 mm bore. Destination **Inner 101.6** gives a 101.6 mm OD. | Choose **Outer** on both ends. The bores stay at 32 and 50 mm, and the ODs are 38 and 56 mm. |

## Checks and contributions

Run `python tests/check_geometry.py --openscad "/path/to/openscad"` with Python 3 and OpenSCAD. The suite checks the Customizer, 60 rendered geometry cases and 36 invalid-input cases. Gauge checks include ring count, diameter, height, lead-in and attached label tabs. Physical fit still needs a print test.

See the [contribution guide](CONTRIBUTING.md) to share a working fit, a measurement report or a model change.

## License

[CC0 1.0 Universal](LICENSE).

# Context for AI-assisted contributions

This file is for any coding assistant working in this repository. Read it alongside [CONTRIBUTING.md](CONTRIBUTING.md). Deliver a focused, reviewable pull request with the implementation, evidence and validation together. No issue or maintainer pre-approval is required. Do not open issues, publish branches or submit PRs unless the contributor asks you to.

## When to edit the SCAD file

**Leave `pipe-adaptor.scad` unchanged when adding or correcting a tool, hose, measurement or fit report.** Edit it only when the requested work requires a change to the model itself, such as fixing a geometry bug or adding a feature.

Use **Pipe Fit** and **Pipe Diameter** directly on each end. Inner fixes the adaptor OD and Outer fixes its ID. For a particular build, use Customizer settings, a saved JSON parameter set or OpenSCAD command-line overrides. Do not add brand dropdowns, hard-coded sizes, automatic offsets or nominal-size lookups to accommodate a connection.

Record confirmed fits in the README, supporting measurements in `docs/measurements/` and published sizes in `docs/reference.md`. If a fit is uncertain, use **Fit Gauge** and a full-depth test piece before reporting it as confirmed.

## Project and files

This is an OpenSCAD model for round vacuum/tool adaptors, with independent Source and Destination connections. Each end exposes only Pipe Fit and Pipe Diameter. Source means flow from and Destination means flow to. The larger calculated OD prints at the bottom. Equal ODs put Source at the bottom.

- `pipe-adaptor.scad` defines the Customizer and geometry.
- `pipe-adaptor.json` contains the Bosch RA1181 adaptor settings under `New set 1`. Preserve this file and `BOSCH Router Table adaptor.stl` when documenting other connections. The README download links pin the STL, JSON and SCAD to the same revision.
- `tests/check_geometry.py` checks the exported controls and rendered meshes.
- `README.md` explains measurements and print settings. Keep its dimension guides and case counts current.
- `docs/render_readme.py` generates `docs/examples.json` and transparent renders, including the Bosch Fit Gauge. Regenerate them when the examples change. Keep the gauge example separate from the full adaptor settings.
- [Reference tables](docs/reference.md) collect published sizes and connection notes. The model takes direct measurements.
- `docs/measurements/` holds detailed reports and supporting evidence for individual connections.

## Dimension rules

- Use mm and degrees. Convert inches with 25.4 mm/in.
- Inner fits inside the mating part. Its ID fixes the adaptor OD. Subtract twice the wall thickness for the adaptor ID.
- Outer fits around the mating part. Its OD fixes the adaptor ID. Add twice the wall thickness for the adaptor OD.
- Apply no offsets or nominal size substitutions. Keep Source Length and Destination Length under Print settings.
- Fit Gauge uses the selected end's Pipe Diameter as the centre. The five default rings span that diameter minus 0.5 mm to plus 0.5 mm in 0.25 mm steps. Check the size table in `docs/reference.md` when adding a diameter. The label gives adaptor OD for Inner and ID for Outer.
- Wall thickness is radial throughout, including the taper, and defaults to 3 mm. Straight engagement excludes the added 45-degree lead-in on both edges. Lead-in must be less than half the wall thickness.

## Updating confirmed measurements

When someone confirms a working fit, add or update one row per connection in the README's [Confirmed measurements](README.md#confirmed-measurements) table. Keep the Customizer layout and defaults unchanged.

1. Identify the exact model and mating end under **Connection**. Use **Pipe Fit** (`Inner` or `Outer`) and **Pipe Diameter (mm)** exactly as reported. Under **How it fits**, say which part slides inside the other.
2. Attribute the confirmation to the person who reported it. Link any detailed measurement report. Keep unconfirmed sizes out of this table, even when another connection uses the same diameter.
3. Label derived dimensions as calculated and state the wall thickness used. A working Pipe Diameter alone does not establish a caliper measurement of the mating part or a documented print test.

The owner confirmed **Inner 57.75 mm** for the Bosch RA1181 Benchtop Router Table dust port and **Inner 101.6 mm** for the 4-inch dust collection hose. In the README example the Bosch is Source and the hose is Destination. The separate [RIDGID LA2520 report](docs/measurements/ridgid-la2520.md) also mentions 57.75 mm, but its physical fit remains unconfirmed.

## Evidence and scope

Use the contributor's measurements or inspectable manufacturer documentation. Verify any external source used for a new claim, and link the exact product/manual section in the catalog. If source access fails, state the limitation; do not claim verification.

Identify the exact model, accessory and connection end. Distinguish bare tool ports, supplied adapters, hose cuffs and vacuum-body inlets. Do not extend one model's dimensions to an entire brand. Round sleeves do not reproduce locking, threaded, stepped or strongly tapered connectors.

Use evidence notes consistently:

- **Manufacturer nominal**: a published hose/port size or compatibility reference; ID/OD remains unknown unless separately specified.
- **Manufacturer-specified ID/OD**: an explicitly dimensioned source, with tolerances when available; not a contributor measurement.
- **Measured**: identified part, dated measurements with depths/method, and supporting photos or equivalent inspectable evidence.
- **Print-fit tested**: a documented successful physical fit with settings, printer/material and tested fit direction. Simulation alone does not qualify.

Attach measurement evidence to the PR or repository. Keep raw measurements separate from dimensions chosen for printing. Do not turn nominal references into model defaults.

## Changing the model

Read the SCAD and tests before editing. Keep independent expected dimensions in the tests. Cover both ends, both fits, changes in wall thickness, print orientation, full-depth test pieces and gauge rings. Preserve invalid-input checks for the supported controls. Keep temporary STLs, test rings and screenshots out of commits unless they are requested deliverables or supporting evidence.

## Validation and handoff

Requirements: Python 3 and the OpenSCAD CLI. Use the contributor's installed executable or ask for its location if unavailable; do not silently install software.

```sh
python tests/check_geometry.py --openscad "/path/to/openscad"
git diff --check
```

On Windows, supply the installed `openscad.exe` path in quotes. The test script creates and cleans temporary meshes. Update README case counts from the actual successful test output, not a guessed count. Do not claim tests or physical fits that were not performed; if OpenSCAD is unavailable, clearly report that validation remains outstanding in the PR description.

For documentation-only changes, check local links, stale references and formatting; no geometry rerun is needed. Existing README illustrations have transparent backgrounds and plain white text without shadows; preserve that style if editing them.

End with a concise summary of the change, evidence, checks and remaining limitations suitable for `.github/pull_request_template.md`. The contributor reviews and submits the completed PR; maintainer review should not require implementing the proposed change.

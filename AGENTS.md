# Context for AI-assisted contributions

This file is for any coding assistant working in this repository. Read it alongside [CONTRIBUTING.md](CONTRIBUTING.md). Deliver a focused, reviewable pull request with the implementation, evidence and validation together. No issue or maintainer pre-approval is required. Do not open issues, publish branches or submit PRs unless the contributor asks you to.

## Project and files

This is an OpenSCAD model for round vacuum/tool adaptors, with independent Source and Destination connections. Both dropdowns expose the same catalog. Source means flow from; Destination means flow to, not bottom/top. The larger calculated adaptor OD prints at the bottom; equal ODs put Source at the bottom.

- `pipe-adaptor.scad`: Customizer parameters, `connection_presets()` and geometry.
- `docs/presets.md`: connection catalog, evidence and manufacturer links.
- `tests/check_geometry.py`: Python-standard-library checks using an installed OpenSCAD CLI; verifies Customizer controls and rendered STL geometry.
- `README.md`: user instructions, dimension illustrations and current check counts.
- `docs/examples.json` and `docs/render_readme.py`: saved examples and transparent renders. Only regenerate if the change affects those examples.

## Dimension rules

- All lengths are mm; inches convert with exactly 25.4 mm/in. Angles are degrees.
- Preset records are `[model ID, mating ID, mating OD, nominal size, evidence]`. The ID/OD describe the actual mating tool, adapter or hose cuff, not the printed adaptor.
- Unknown catalog dimensions use `undef`. Custom measurement fields use 0 for unknown. Known ID must be smaller than known OD.
- `inside` uses mating ID: adaptor OD = selected diameter - clearance; adaptor ID = adaptor OD - 2 * wall thickness.
- `over` uses mating OD: adaptor ID = selected diameter + clearance; adaptor OD = adaptor ID + 2 * wall thickness.
- Clearance is diametral; radial gap is half of it. Preset adjustment modifies the selected preset diameter before clearance. It is ignored for Custom measurements.
- `allowNominalFallback` uses the nominal reference only when the selected catalog surface is unknown. With fallback disabled, an unknown selected surface must fail rather than invent a dimension.
- Wall thickness is radial, including on the taper; default 3 mm. Straight engagement excludes the added 45-degree lead-in at each mouth.
- Nominal port/hose compatibility does not establish an exact ID/OD pair. Never infer missing mating dimensions from adaptor wall thickness or copy the nominal size into both fields.

## Evidence and scope

Use the contributor's measurements or inspectable manufacturer documentation. Verify any external source used for a new claim, and link the exact product/manual section in the catalog. If source access fails, state the limitation; do not claim verification.

Identify the exact model, accessory and connection end. Distinguish bare tool ports, supplied adapters, hose cuffs and vacuum-body inlets. Do not extend one model's dimensions to an entire brand. Round sleeves do not reproduce locking, threaded, stepped or strongly tapered connectors.

Use evidence notes consistently:

- **Manufacturer nominal**: a published hose/port size or compatibility reference; ID/OD remains unknown unless separately specified.
- **Manufacturer-specified ID/OD**: an explicitly dimensioned source, with tolerances when available; not a contributor measurement.
- **Measured**: identified part, dated measurements with depths/method, and supporting photos or equivalent inspectable evidence.
- **Print-fit tested**: a documented successful physical fit with settings, printer/material and tested fit direction. Simulation alone does not qualify.

Nominal presets are welcome without a physical test. Attach measurement evidence to the PR or repository; a separate issue is unnecessary. Preserve raw measurements independently of printer adjustments. Never invent an issue/PR URL; cite the manufacturer source or a real repository evidence file until a PR link exists. Do not relabel existing presets without evidence.

## Adding or updating a preset

1. Read the current SCAD catalog and tests before editing. Preserve existing work, stable model IDs and defaults; a preset contribution should not change geometry or redesign the UI.
2. Add the catalog record and matching entries to **both** `sourceModel` and `destinationModel` dropdown comments, in the same order. Use a readable label naming the model, connection and nominal status where applicable.
3. Update `docs/presets.md` with ID, OD, nominal size, evidence, date and connection limitations. Update README coverage if useful. Keep evidence accessible without a maintainer doing fresh research.
4. Update independent expected values in `tests/check_geometry.py`; do not derive test expectations from the SCAD catalog. `ALL_PRESETS` order must match the dropdowns. Brand dictionaries currently feed that combined catalog.
5. For known ID/OD data, update `resolved_settings()` to select the correct surface instead of always using nominal size. The current PVC preset demonstrates fit-dependent expectations. Partial pairs need explicit cases for the known surface, unknown-surface strict failure and fallback (if a nominal reference exists). Do not treat a record with no nominal size as Custom just because the existing helper uses `None` for Custom entries.
6. Check new options on both ends with both fit directions. Nominal-only entries also need strict-mode rejection coverage. Retain the existing geometry and invalid-input checks rather than weakening them to make a new entry pass.

## Validation and handoff

Requirements: Python 3 and the OpenSCAD CLI. Use the contributor's installed executable or ask for its location if unavailable; do not silently install software.

```sh
python tests/check_geometry.py --openscad "/path/to/openscad"
git diff --check
```

On Windows, supply the installed `openscad.exe` path in quotes. The test script creates and cleans temporary meshes. Update README case counts from the actual successful test output, not a guessed count. Do not claim tests or physical fits that were not performed; if OpenSCAD is unavailable, clearly report that validation remains outstanding in the PR description.

For documentation-only changes, check local links, stale references and formatting; no geometry rerun is needed. Existing README illustrations have transparent backgrounds and plain white text without shadows; preserve that style if editing them.

End with a concise summary of the change, evidence, checks and remaining limitations suitable for `.github/pull_request_template.md`. The contributor reviews and submits the completed PR; maintainer review should not require implementing the proposed preset.

# Pipe adaptor

Connect your tools to your shop vacuum or dust collection hose with a custom, 3D-printable adaptor. [pipe-adaptor.scad](pipe-adaptor.scad) lets you select common size presets or enter the measurements of each connection and choose whether the adaptor slips **inside** or **over** it. OpenSCAD then creates a model with adjustable fit, engagement lengths, and wall thickness, ready to export for printing.

**Contribute a preset:** submit a pull request with your changes and supporting dimensions. See the [short contribution guide](CONTRIBUTING.md); [AGENTS.md](AGENTS.md) provides context for AI coding tools.

![Transparent render of the default adaptor, showing its two straight connection ends and central taper.](docs/adaptor-transparent.png)

All dimensions are in **millimetres**. Both ends have straight bores and straight outside engagement surfaces. The model makes smooth round connections; it does not reproduce locking tabs, threads, bayonet fittings, or proprietary cuffs. See the [workshop photo](Print2.png) for a connection in use. Measure and test your own fit.

## Start here

Think of the connection as **Source (flow from) -> adaptor -> Destination (flow to)**. The source is usually the tool's dust port; the destination is usually the hose leading to the vacuum.

1. Measure each mating connection. If the adaptor goes **inside**, measure the socket's inside diameter (ID). If it goes **over**, measure the port's outside diameter (OD).
2. In **Source**, choose the connection model and how the adaptor fits it. Use **Custom measurement** to enter the mating part's inner and outer diameters.
3. In **Destination**, do the same for the vacuum hose or other receiving connection. The controls are identical on both sides.
4. Set the insertion length and clearance for each end. The default wall is **3 mm**. Lead-ins add length beyond the straight insertion section.
5. Under **Print settings**, select **Both test pieces**, render, and export an STL. Source is on the left; destination is on the right. Fit-test before selecting **Full adaptor** and printing it.

The larger end is placed on the build plate automatically. Flow direction does not mean up or down in the printed model. For equal outside diameters, the source is placed on the bottom.

## Practical starting defaults

- **Wall:** 3 mm radial thickness.
- **Insertion length:** 26 mm at each end, plus a 0.6 mm lead-in.
- **Clearance:** 0.4 mm on diameter at each end, a starting allowance for a sliding fit.
- **Transition:** automatic, approximately 26.6 degrees from vertical.
- **Preset sizing:** nominal fallback enabled so every size preset can generate a starting model.

Custom ID/OD values remain editable. Printed fit still depends on your measured connection, printer, and material; use the test-piece modes to tune clearance before a full print.

## Connection controls

Both sections have the same controls in the same order:

| Control | What to choose |
| --- | --- |
| Model | One dropdown with all supported tool, vacuum, hose, and 4-inch pipe connections, plus Custom measurement |
| Fit | Whether this adaptor end goes inside or over the mating part |
| Inner diameter | Mating part ID; used for Custom and the Stanley measured-tool entry. Zero means unknown |
| Outer diameter | Mating part OD; used for Custom and the Stanley measured-tool entry. Zero means unknown |
| Length | Full straight insertion length, excluding the added lead-in |
| Clearance | Total diameter allowance; positive makes the fit looser |
| Preset adjustment | Correction to the selected preset ID or OD; leave zero for Custom |

There are no brand selectors or separate brand-specific menus. Source and destination settings are independent: either can be custom or use any named preset, including the same preset at both ends.

Presets store **inner diameter and outer diameter separately**. An `inside` fit uses the mating part's **ID**; an `over` fit uses its **OD**. The adaptor's wall thickness never determines the mating part's other diameter. With Custom selected, enter both measurements if known, or enter zero for an unknown dimension. A known pair must have OD greater than ID. Only the dimension needed for the chosen fit is required.

For a named preset, the custom measurement fields are ignored. Use the preset's documented pair or choose Custom and enter your actual measurements. Preset adjustment corrects the selected ID/OD; clearance then controls fit. For example, a mating ID of 57.5 mm and an inside-fit clearance of 0.4 mm produces an adaptor OD of 57.1 mm.

**Presets render immediately by default.** `allowNominalFallback = true` uses the nominal size when the selected mating ID/OD is unknown. The console identifies this as unverified; missing ID/OD values are not filled with guesses. Disable this option to require documented dimensions, or use Custom measurements for your actual connection.

The [preset catalog](docs/presets.md) distinguishes documented ID/OD from nominal size references and explains how to record measured pairs. The console shows both mating dimensions, which dimension was selected, the calculated adaptor ID/OD, and the overall height. Default diametral clearance is 0.4 mm (0.2 mm per side); confirm fit with trial prints.

**Milwaukee presets** are available in both dropdowns: 0880-20, 0960-20, 0970-20 PACKOUT, 0910-20, 0920-20 and 0930-20 vacuum hoses; the 2831-20 track saw; and the supplied hose adapters for the 2648-20 and 2837-20 sanders (three hose sizes each). These are nominal starting sizes with unknown mating ID/OD. Sander entries refer to the supplied adapter, not the bare tool outlet. See the [catalog and manufacturer sources](docs/presets.md) before measuring and printing a fit test.

**Kreg presets** include the Edge KPTEDGE100B loose tenon joiner (1-1/4-inch dust-port reference) and KPTWDV026B Ionic Drive Wet/Dry Vac universal connector (separate 1-1/4-inch and 36 mm references). All three appear in both dropdowns. The two vacuum sizes describe compatible connections, not a documented ID/OD pair; select Custom for measured dimensions. Manufacturer sources and connection details are in the [preset catalog](docs/presets.md).

### Connecting a 4-inch pipe

Both dropdowns include two distinct pipe references:

| Preset | Mating ID | Mating OD | Use |
| --- | ---: | ---: | --- |
| **4 in Schedule 40 PVC** (`pvc_sch40_4`) | 102.2604 mm (catalog nominal ID) | 114.3 mm | Documented pipe dimensions; measure your piece for print fit |
| **Standard 4 in pipe** (`pipe_4`) | Unknown | Unknown | Generic 101.6 mm reference; requires measured Custom dimensions or explicit nominal fallback |

The Schedule 40 figures come from [Charlotte Pipe's catalog, p. 28](https://www.charlottepipe.com/uploads/documents/technical/BR-PK.pdf#page=28): 4.026-inch nominal ID and 4.500-inch OD. They describe the pipe barrel, not a fitting socket, and are not exact measurements of your individual pipe.

For a destination that slips **inside** Schedule 40 pipe:

```scad
destinationModel = "pvc_sch40_4";
destinationFit = "inside";
destinationPresetAdjustment = 0;
destinationLength = 26;
destinationClearance = 0.4;
outputMode = "destination";
```

This produces an adaptor OD of **101.8604 mm**. Switching to `over` uses the 114.3 mm pipe OD instead and produces an adaptor ID of **114.7 mm**. Configure the source independently, then select `outputMode = "adaptor"` after checking test-piece fit. Use the equivalent `source` controls for a pipe at the other end.

## Choose the fit at each end

**OD** is measured across the outside of a tube. **ID** is measured across its opening. Measure the rigid cuff you will connect to, rather than the flexible hose farther down its length.

```text
Adaptor goes INSIDE a socket           Adaptor goes OVER a port

     existing socket                       adaptor socket
   +-----------------+                   +-----------------+
   |  +-----------+  |                   |  +-----------+  |
   |  |  adaptor  |  |                   |  | tool port |  |
   |  +-----------+  |                   |  +-----------+  |
   +-----------------+                   +-----------------+

Match adaptor OD to socket ID.         Match adaptor ID to port OD.
(End views; gaps exaggerated.)
```

Use calipers in two directions and at more than one depth. A cuff can be tapered or slightly oval. Also measure how far the parts can overlap before hitting a shoulder, bend, or obstruction. This model's mating surfaces are cylindrical; a tapered cuff may need a different design.

**Clearance is a total diameter allowance**, not a per-side gap. Positive clearance makes either fit looser. For example, 0.4 mm leaves a theoretical 0.2 mm gap on each side. This is a trial value, not a guaranteed fit; printer calibration, material, polygon resolution, and cuff flexibility matter.

| Fit selection | Enter this measured diameter | Calculated straight-section dimensions |
| --- | --- | --- |
| `inside` | Socket/cuff ID | Adaptor OD = measurement - clearance; ID = OD - 2 * wall |
| `over` | Port OD | Adaptor ID = measurement + clearance; OD = ID + 2 * wall |

These rules work at **both ends**. Source and destination identity, fit, and length stay together when the model is oriented for printing. For equal outside diameters, the source end goes on the bottom.

## Settings and dimensions

The drawings use the Customizer control names, with the corresponding code names where useful. For example, **Source Length** is `sourceLength`. The matching descriptions in OpenSCAD explain the same measurements. Dimensions are in millimetres; angles are in degrees. These transparent schematics use plain white text and are best viewed on a dark background.

![Longitudinal section showing Source Length, Destination Length, Transition Length, Transition Angle, Lead In and calculated total height.](docs/dimensions.svg)

Source is the smaller, upper end **in this illustration only**. OpenSCAD places the larger calculated adaptor OD on the build plate, so Source and Destination can swap positions. Their settings always stay with their respective connections. Straight Length excludes the added Lead In at each mouth.

![Mating part inner and outer diameters, over and inside fits, and diametral clearance for Source and Destination.](docs/connection-dimensions.svg)

**Inner Diameter and Outer Diameter describe the mating tool, pipe or hose**, not the printed adaptor. An **inside** fit uses the mating ID; an **over** fit uses the mating OD. The printed adaptor dimensions are calculated after applying Clearance, then Wall Thickness. Orange identifies the mating part and blue identifies the adaptor.

**Source Preset Adjustment** (`sourcePresetAdjustment`) and **Destination Preset Adjustment** (`destinationPresetAdjustment`) correct the selected preset diameter before Clearance is applied. They are corrections rather than additional physical features: for example, preset ID 57.5 + adjustment 0.5 − inside-fit clearance 0.4 = adaptor OD 57.6 mm. Custom measurements ignore these adjustments.

![Enlarged wall sections showing radial Wall Thickness and equal axial and radial Lead In dimensions for over and inside fits.](docs/lead-in-dimensions.svg)

The 45-degree Lead In is an inside chamfer for an **over** fit or an outside chamfer for an **inside** fit. It adds length beyond the straight engagement. At the mouth, the chamfer reduces the wall by Lead In, so mouth diameters differ from the calculated straight-section diameters. Wall Thickness is measured radially, including along the transition, not perpendicular to the slope.

| Setting | Default | Meaning |
| --- | --- | --- |
| `sourceModel` / `destinationModel` | `custom` / `custom` | Connection model or Custom measurement; the same dropdown options on both sides |
| `sourcePresetAdjustment` / `destinationPresetAdjustment` | 0 / 0 | Added to selected preset ID/OD before clearance; ignored for Custom |
| `sourceFit` / `destinationFit` | `over` / `inside` | Where each adaptor end fits relative to the mating part |
| `sourceInnerDiameter` / `destinationInnerDiameter` | 40.6 / 101.6 | Custom mating ID; zero means unknown |
| `sourceOuterDiameter` / `destinationOuterDiameter` | 46.6 / 107.6 | Custom mating OD; zero means unknown |
| `allowNominalFallback` | `true` | Use nominal starting sizes when ID/OD is unknown; disable for strict dimension checking |
| `sourceLength` / `destinationLength` | 26 / 26 | Full straight engagement length, excluding lead-in |
| `sourceClearance` / `destinationClearance` | 0.4 / 0.4 | Nonnegative diametral allowance; positive is looser |
| `wallThickness` | 3 | Radial wall in the straight sections and transition |
| `leadIn` | 0.6 | Added chamfer length at each mouth; 0 disables; must be less than wall thickness |
| `transitionLength` | 0 | 0 = automatic; positive = explicit transition height |
| `transitionAngle` | approximately 26.565 degrees | Automatic taper angle from vertical, strictly between 0 and 90 degrees |
| `outputMode` | `adaptor` | `adaptor`, `both`, `source`, or `destination` |
| `previewSegments` / `renderSegments` | 60 / 120 | Circle segments for preview / render and export; integers of at least 24 |

```text
D = larger calculated adaptor OD
d = smaller calculated adaptor OD

automatic transition height = (D - d) / (2 * tan(transitionAngle))
full height = sourceLength + destinationLength + transition height + 2 * leadIn
single test-piece height = that connection's length + leadIn
```

Equal ODs produce a straight coupler with no transition; an explicit transition length is ignored with a console message. Wall thickness is **radial** along the taper, not measured perpendicular to its slope. A short, steep transition has a thinner wall normal to the slope and a more demanding overhang.

The Custom measurement defaults are illustrative dimensions, not a product preset. They give adaptor source OD/ID **53.0 / 47.0 mm**, destination OD/ID **101.2 / 95.2 mm**, a **48.2 mm** transition, and **101.4 mm** full height including lead-ins. The larger bore remains 95.2 mm throughout its straight engagement section.

At the default 120 export segments, circles are still polygon approximations. Preview uses fewer segments for speed; use matching preview/export values if comparing fits visually. Test pieces and full adaptors always share `renderSegments` when exported.

### Worked example

Suppose a tool port measures **40.0 mm OD**, the adaptor should fit **over** it, and a vacuum cuff measures **64.0 mm ID**, with the adaptor fitting **inside**. Use a trial clearance of 0.4 mm, 26 mm straight engagements and a 3 mm radial wall:

```scad
sourceModel = "custom";
destinationModel = "custom";
sourceFit = "over";
sourceInnerDiameter = 0; // Not measured; not needed for an over fit.
sourceOuterDiameter = 40.0;
sourceLength = 26;
sourceClearance = 0.4;
destinationFit = "inside";
destinationInnerDiameter = 64.0;
destinationOuterDiameter = 0; // Not measured; not needed for an inside fit.
destinationLength = 26;
destinationClearance = 0.4;
wallThickness = 3;
leadIn = 0.6;
transitionLength = 0;
transitionAngle = 26.565051177078;
outputMode = "both"; // Fit-test, then change to "adaptor".
```

Replace the existing assignments rather than appending duplicates. Calculated source OD/ID is 46.4 / 40.4 mm; destination OD/ID is 63.6 / 57.6 mm. The full adaptor has a 17.2 mm transition and is **70.4 mm** tall including lead-ins. These hypothetical measurements are not a product preset.

## Rendered connection examples

These transparent images are rendered from the actual OpenSCAD geometry. They illustrate **nominal settings**, not physically verified brand fits. Their saved parameter sets explicitly enable `allowNominalFallback = true`; the actual brand mating IDs and ODs are unknown. Both examples assume the source fits **over** a port and the destination fits **inside** a receiving connection. Confirm those directions and measure your actual mating surfaces. Colors identify the examples only; the two images are fitted to their frames and are not at the same scale.

| Festool ETS to standard 4-inch pipe | RYOBI PBLCS300 to RIDGID vacuum hose |
| --- | --- |
| <img src="docs/festool-to-4-inch.png" width="380" alt="Transparent green render of an adaptor with a narrow Festool ETS source end and a wide 4-inch pipe destination end." /> | <img src="docs/ryobi-to-ridgid.png" width="380" alt="Transparent orange render of an adaptor connecting a RYOBI PBLCS300 adapter reference to a RIDGID LA2520 hose reference." /> |
| Source: **Festool ETS 125/3, 150/3 or 150/5**, 27 mm reference | Source: **RYOBI PBLCS300 supplied adapter**, 1-1/4-inch reference |
| Destination: **Standard 4 in pipe**, 101.6 mm reference | Destination: **RIDGID LA2520 hose**, 2-1/2-inch reference |
| `sourceModel = "festool_ets"` | `sourceModel = "ryobi_pblcs300_125"` |
| `destinationModel = "pipe_4"` | `destinationModel = "ridgid_la2520"` |
| Source OD / ID: **33.4 / 27.4 mm** | Source OD / ID: **38.15 / 32.15 mm** |
| Destination OD / ID: **101.2 / 95.2 mm** | Destination OD / ID: **63.1 / 57.1 mm** |
| Full height: **121.0 mm** | Full height: **78.15 mm** |

Both use 26 mm straight insertion lengths, 0.4 mm diametral clearance at each end, zero preset adjustments, 3 mm radial walls, 0.6 mm lead-ins, and the automatic transition angle of approximately 26.565 degrees. Dimensions in the table describe the straight sections, not the chamfered mouths. The RIDGID reference is for the hose family, not the vacuum body's inlet; the 4-inch pipe reference does not specify a plumbing standard.

The exact settings are saved in [docs/examples.json](docs/examples.json). To export either example from the command line (with OpenSCAD on PATH):

```powershell
openscad -p docs/examples.json -P "Festool ETS to 4-inch pipe" -o festool-to-4-inch.stl pipe-adaptor.scad
openscad -p docs/examples.json -P "RYOBI PBLCS300 to RIDGID LA2520" -o ryobi-to-ridgid.stl pipe-adaptor.scad
```

Add `-D 'outputMode="both"'` to export fit-test pieces instead of the full adaptor. Adjust the saved settings to match your measurements before printing. Manufacturer references are listed in the [preset catalog](docs/presets.md).

All embedded README images have transparent backgrounds. The photo is kept separately as a link. To regenerate the three model renders and example parameter sets, run:

```powershell
python docs/render_readme.py --openscad "C:\Program Files\OpenSCAD (Nightly)\openscad.exe"
```

## Common tool and vacuum size references

The [preset catalog](docs/presets.md) lists every dropdown entry, its separate mating ID and OD (or Unknown), its nominal size, the applicable model or hose family, and its source. A hose family size may differ from the actual cuff ID/OD or vacuum inlet.

### Building a verified preset

Enter your caliper measurement directly; do not enter a precomputed adaptor OD into a measurement field. For a reusable verified preset, record the exact tool and vacuum models, cuff/adapter part numbers, measured ID/OD, fit directions, engagement lengths, clearances, wall, lead-in, transition settings, export resolution, material, printer settings, and fit-test results. A brand name and nominal diameter alone are not enough.

## Printing and checking the fit

- Use the larger end on the build plate. The automatic default taper is approximately 26.6 degrees from vertical. Check both the transition and mouth chamfers in the slicer; support requirements depend on the print setup.
- Test pieces preserve the mating ends' orientation from the full adaptor, including which mouth faces the bed. They omit the central transition. They test fit and insertion depth, not the full adaptor's strength or clearance around the tool body.
- Increase the relevant end's clearance if it is too tight. Both fit directions become looser with positive clearance. A fit that stops partway may indicate a tapered or obstructed mating part.
- Full straight engagement is preserved; lead-ins add insertion depth. There is no insertion stop, retention bead, or clamp feature.
- Avoid scaling the entire STL to correct one fit: that changes both ends, lengths and wall thickness together.

## Programmatic use

For programmatic reuse, import definitions with `use <pipe-adaptor.scad>` and build complete connection records. The supplied wall value must match in `connection()` and `pipeAdaptor()`:

```scad
use <pipe-adaptor.scad>
$fn = 120;
pipeAdaptor(
    connection(40, 26, "over", 0.4, 3, "Tool"),
    connection(64, 26, "inside", 0.4, 3, "Vacuum"),
    wall = 3, chamfer = 0.6
);
```

## Validation

[Geometry regression checks](tests/check_geometry.py) render 205 valid cases and reject 105 invalid-input cases using OpenSCAD. They check closed manifold meshes, triangle winding, component counts, bore/outer dimensions at multiple engagement depths, transition dimensions, lead-ins, total height, and test-piece placement. Cases include equal diameters, reversed sizes with unequal lengths, all inside/over combinations, and lead-ins enabled/disabled. They also verify matching Source/Destination controls, every model on either end in both fit directions, independent settings, ID/OD selection, unknown dimensions, explicit nominal fallback, invalid diameter pairs, and custom measurement behavior. These checks passed with OpenSCAD 2026.10.31; physical fit testing is still required.

```powershell
python tests/check_geometry.py --openscad "C:\Program Files\OpenSCAD (Nightly)\openscad.exe"
```

## License

[CC0 1.0 Universal](LICENSE).

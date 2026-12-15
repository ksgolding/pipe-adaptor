# Contributing

Submit a pull request (PR, called a merge request or MR on some platforms) with your changes, supporting evidence and check results together. No issue or advance approval is needed. AI-assisted contributions are welcome; please review the proposed changes before submitting.

## Three steps

1. Fork this repository and create a branch for your change.
2. Choose the files below. Leave `pipe-adaptor.scad` and the saved Bosch settings unchanged for measurement reports.
3. Open a pull request against this repository's default branch. Include the exact model and connection, your evidence, and the checks performed. State whether a physical fit test was done.

## Where to contribute

| Contribution | Where it goes |
| --- | --- |
| A working fit | Add a row to [Confirmed measurements](README.md#confirmed-measurements) with the exact connection, Pipe Fit, Pipe Diameter in mm and how it fits. Credit the reporter and link the evidence. |
| Caliper readings or a fit under investigation | Add a Markdown report under `docs/measurements/`. See the [LA2520 report](docs/measurements/ridgid-la2520.md) for an example with unknown dimensions. |
| Published sizes | Update the [dimension reference](docs/reference.md) with a source link. Include the five-ring range for a new diameter. |
| Geometry or Customizer change | Update the model, [geometry checks](tests/check_geometry.py) and affected documentation together. |

## What to provide

- **Manufacturer information:** link the exact product/manual and identify the relevant page or section. A published hose size is a nominal reference unless ID or OD is explicitly specified.
- **Your measurements:** identify the model, accessory and mating end; give the date, method, ID/OD in mm and available straight engagement depth. Measure at named depths in two perpendicular directions to reveal taper or ovality. Include caliper photos in the PR or repository where possible. Mark unmeasured dimensions as unknown.
- **If fit-tested:** include the settings or example JSON, project version, printer, material, orientation and result. Mention scaling or post-processing. Keep measured part dimensions separate from printer fit adjustments.

Use the [Fit Gauge](README.md#quick-print-sizing-gauge) to narrow down a diameter. Confirm the result at full engagement before reporting a working fit. Record Pipe Fit, Pipe Diameter, Wall Thickness and straight engagement separately from raw caliper readings.

For documentation, check links and run `git diff --check`. For model changes, also run `python tests/check_geometry.py --openscad "/path/to/openscad"` with Python 3 and your installed OpenSCAD executable. Report any checks you could not run.

## Using an AI tool

Open your fork in your preferred coding tool. Ask it to read [AGENTS.md](AGENTS.md); tools that do not automatically load that file can use it as an attachment or pasted context. Then use a prompt like:

```text
Read AGENTS.md and add or update a measurement report for:
Brand/model:
Exact connection (bare port, adapter, or hose end):
Manufacturer link and relevant section:
Measured ID/OD and measurement depths, if available:
Available straight engagement, if known:
Pipe Fit, Pipe Diameter, Wall Thickness and straight engagement:
Gauge or full-depth test, printer, material and result, if available:

Use only supported dimensions; leave unknowns unknown. Keep raw measurements
separate from the Pipe Fit and Pipe Diameter used for printing.
Leave the model and saved Bosch settings unchanged. Add only confirmed
fits to the README and keep published sizes in docs/reference.md.
Run the required checks if available, and report anything not run.
Prepare a short PR description with evidence and validation results.
```

Review the dimensions and source links yourself, then submit the PR. The contributor supplies the completed change; the maintainer reviews it rather than researching or implementing the request.

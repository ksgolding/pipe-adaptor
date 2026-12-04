# Contributing

Submit a pull request (PR, called a merge request or MR on some platforms) with the preset changes, supporting evidence and check results together. No issue or advance approval is needed. AI-assisted contributions are welcome; please review the proposed changes before submitting.

## Three steps

1. Fork this repository and create a branch for your change.
2. Add or update the preset, documentation and relevant checks. You can do this yourself or ask an AI coding tool to follow [AGENTS.md](AGENTS.md).
3. Open a pull request against this repository's default branch. Include the exact model and connection, your evidence, and the checks performed. State whether a physical fit test was done.

## What to provide

- **Manufacturer information:** link the exact product/manual and identify the relevant page or section. A published hose size is a nominal reference unless ID or OD is explicitly specified.
- **Your measurements:** identify the model, accessory and mating end; give the date, method, ID/OD in mm and available straight engagement depth. Measure at named depths in two perpendicular directions to reveal taper or ovality. Include caliper photos in the PR or repository where possible. Mark unmeasured dimensions as unknown.
- **If fit-tested:** include the settings or preset JSON, project version, printer, material, orientation and result. Mention scaling or post-processing. Keep measured part dimensions separate from printer clearance adjustments.

Manufacturer nominal data is enough to propose a nominal preset; a physical fit test is not required. Only claim **Measured** or **Print-fit tested** when the attached evidence supports it. Prefer a focused PR for one connection or a closely related family.

## Using an AI tool

Open your fork in your preferred coding tool. Ask it to read [AGENTS.md](AGENTS.md); tools that do not automatically load that file can use it as an attachment or pasted context. Then use a prompt like:

```text
Read AGENTS.md and add or update a pipe-adaptor preset for:
Brand/model:
Exact connection (bare port, adapter, or hose end):
Manufacturer link and relevant section:
Measured ID/OD and measurement depths, if available:
Available straight engagement, if known:
Fit-test settings/result, if available:

Use only supported dimensions; leave unknowns unknown. Update both
dropdowns, the preset catalog and independent test expectations.
Run the required checks if available, and report anything not run.
Prepare a short PR description with evidence and validation results.
```

Review the dimensions and source links yourself, then submit the PR. The contributor supplies the completed change; the maintainer reviews it rather than researching or implementing the request.

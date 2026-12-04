// Pipe adaptor. Dimensions and diametral clearances are in millimetres.

/* [Source] */
// Connection model or hose size. Nominal presets require measuring and a fit test.
sourceModel = "custom"; // [custom:Custom measurement, festool_ets:Festool ETS 125/3 or 150/3 or 150/5 - 27 mm nominal, festool_ts55_d27:Festool TS 55 FEQ-F - D27 connection nominal, festool_ts55_d36:Festool TS 55 FEQ-F - D36 connection nominal, festool_kapex_d36:Festool KAPEX KS 120 - D36 connection nominal, ryobi_pblcs300_125:RYOBI PBLCS300 adapter - 1-1/4 in nominal, ryobi_pblcs300_1875:RYOBI PBLCS300 adapter - 1-7/8 in nominal, ridgid_r4512:RIDGID R4512 dust chute - 4 in nominal, dewalt_dwe7491rs:DEWALT DWE7491RS dust port - 2-1/2 in nominal, dewalt_miter_150:DEWALT standard miter duct - 1-1/2 in nominal, stanley_measured:Stanley tool - use measured diameter, pvc_sch40_4:4 in Schedule 40 PVC - ID 102.2604 / OD 114.3 mm, pipe_4:Standard 4 in pipe - 101.6 mm diameter, dust_4:Dust collection hose 4 in - nominal, shopvac_125:Shop-Vac accessories 1-1/4 in - nominal, generic_1875:Generic hose 1-7/8 in - nominal, generic_250:Generic hose 2-1/2 in - nominal, festool_d27:Festool D27 hose - nominal, festool_d36:Festool D36 hose - nominal, ryobi_a32vh05:RYOBI A32VH05 / RY40WD01 hose 1-7/8 in - nominal, stanley_sl18116p:Stanley SL18116P hose 1-1/4 in - nominal, stanley_sl18191p:Stanley SL18191P hose 1-7/8 in - nominal, ridgid_la2520:RIDGID LA2520 hose 2-1/2 in - nominal, ridgid_la2570:RIDGID LA2570 hose 1-7/8 in - nominal, dewalt_dxv09p:DEWALT DXV09P hose 1-7/8 in - nominal, milwaukee_0880:Milwaukee 0880-20 M18 2 gal hose - 1-1/4 in nominal, milwaukee_0960:Milwaukee 0960-20 M12 FUEL 1.6 gal hose - 1-1/4 in nominal, milwaukee_0970:Milwaukee 0970-20 M18 FUEL PACKOUT 2.5 gal hose - 1-1/4 in nominal, milwaukee_0910:Milwaukee 0910-20 M18 FUEL 6 gal hose - 1-7/8 in nominal, milwaukee_0920:Milwaukee 0920-20 M18 FUEL 9 gal hose - 1-7/8 in nominal, milwaukee_0930:Milwaukee 0930-20 M18 FUEL 12 gal hose - 2-1/2 in nominal, milwaukee_2831_1875:Milwaukee 2831-20 track saw vac port - 1-7/8 in hose nominal, milwaukee_2648_125:Milwaukee 2648-20 sander supplied adapter - 1-1/4 in hose nominal, milwaukee_2648_1875:Milwaukee 2648-20 sander supplied adapter - 1-7/8 in hose nominal, milwaukee_2648_250:Milwaukee 2648-20 sander supplied adapter - 2-1/2 in hose nominal, milwaukee_2837_125:Milwaukee 2837-20 sander supplied adapter - 1-1/4 in hose nominal, milwaukee_2837_1875:Milwaukee 2837-20 sander supplied adapter - 1-7/8 in hose nominal, milwaukee_2837_250:Milwaukee 2837-20 sander supplied adapter - 2-1/2 in hose nominal, kreg_kptedge100b_125:Kreg Edge KPTEDGE100B loose tenon joiner - 1-1/4 in port nominal, kreg_kptwdv026b_125:Kreg KPTWDV026B Ionic Drive vac universal connector - 1-1/4 in nominal, kreg_kptwdv026b_36:Kreg KPTWDV026B Ionic Drive vac universal connector - 36 mm nominal]
// How this adaptor end fits the mating connection.
sourceFit = "over"; // [inside:Adaptor goes inside, over:Adaptor goes over]
// Source Inner Diameter — mating part ID; Custom/Stanley measured only. 0 = unknown.
sourceInnerDiameter = 40.6; // [0:0.1:300]
// Source Outer Diameter — mating part OD; Custom/Stanley measured only. 0 = unknown.
sourceOuterDiameter = 46.6; // [0:0.1:300]
// Source Length — straight engagement in mm, excluding Lead In.
sourceLength = 26; // [1:0.1:150]
// Source Clearance — total diameter allowance in mm; gap per side is half this value.
sourceClearance = 0.4; // [0:0.05:3]
// Source Preset Adjustment — correction in mm to selected preset ID/OD before Clearance; ignored for Custom.
sourcePresetAdjustment = 0; // [-30:0.05:30]

/* [Destination] */
// Connection model or hose size. Nominal presets require measuring and a fit test.
destinationModel = "custom"; // [custom:Custom measurement, festool_ets:Festool ETS 125/3 or 150/3 or 150/5 - 27 mm nominal, festool_ts55_d27:Festool TS 55 FEQ-F - D27 connection nominal, festool_ts55_d36:Festool TS 55 FEQ-F - D36 connection nominal, festool_kapex_d36:Festool KAPEX KS 120 - D36 connection nominal, ryobi_pblcs300_125:RYOBI PBLCS300 adapter - 1-1/4 in nominal, ryobi_pblcs300_1875:RYOBI PBLCS300 adapter - 1-7/8 in nominal, ridgid_r4512:RIDGID R4512 dust chute - 4 in nominal, dewalt_dwe7491rs:DEWALT DWE7491RS dust port - 2-1/2 in nominal, dewalt_miter_150:DEWALT standard miter duct - 1-1/2 in nominal, stanley_measured:Stanley tool - use measured diameter, pvc_sch40_4:4 in Schedule 40 PVC - ID 102.2604 / OD 114.3 mm, pipe_4:Standard 4 in pipe - 101.6 mm diameter, dust_4:Dust collection hose 4 in - nominal, shopvac_125:Shop-Vac accessories 1-1/4 in - nominal, generic_1875:Generic hose 1-7/8 in - nominal, generic_250:Generic hose 2-1/2 in - nominal, festool_d27:Festool D27 hose - nominal, festool_d36:Festool D36 hose - nominal, ryobi_a32vh05:RYOBI A32VH05 / RY40WD01 hose 1-7/8 in - nominal, stanley_sl18116p:Stanley SL18116P hose 1-1/4 in - nominal, stanley_sl18191p:Stanley SL18191P hose 1-7/8 in - nominal, ridgid_la2520:RIDGID LA2520 hose 2-1/2 in - nominal, ridgid_la2570:RIDGID LA2570 hose 1-7/8 in - nominal, dewalt_dxv09p:DEWALT DXV09P hose 1-7/8 in - nominal, milwaukee_0880:Milwaukee 0880-20 M18 2 gal hose - 1-1/4 in nominal, milwaukee_0960:Milwaukee 0960-20 M12 FUEL 1.6 gal hose - 1-1/4 in nominal, milwaukee_0970:Milwaukee 0970-20 M18 FUEL PACKOUT 2.5 gal hose - 1-1/4 in nominal, milwaukee_0910:Milwaukee 0910-20 M18 FUEL 6 gal hose - 1-7/8 in nominal, milwaukee_0920:Milwaukee 0920-20 M18 FUEL 9 gal hose - 1-7/8 in nominal, milwaukee_0930:Milwaukee 0930-20 M18 FUEL 12 gal hose - 2-1/2 in nominal, milwaukee_2831_1875:Milwaukee 2831-20 track saw vac port - 1-7/8 in hose nominal, milwaukee_2648_125:Milwaukee 2648-20 sander supplied adapter - 1-1/4 in hose nominal, milwaukee_2648_1875:Milwaukee 2648-20 sander supplied adapter - 1-7/8 in hose nominal, milwaukee_2648_250:Milwaukee 2648-20 sander supplied adapter - 2-1/2 in hose nominal, milwaukee_2837_125:Milwaukee 2837-20 sander supplied adapter - 1-1/4 in hose nominal, milwaukee_2837_1875:Milwaukee 2837-20 sander supplied adapter - 1-7/8 in hose nominal, milwaukee_2837_250:Milwaukee 2837-20 sander supplied adapter - 2-1/2 in hose nominal, kreg_kptedge100b_125:Kreg Edge KPTEDGE100B loose tenon joiner - 1-1/4 in port nominal, kreg_kptwdv026b_125:Kreg KPTWDV026B Ionic Drive vac universal connector - 1-1/4 in nominal, kreg_kptwdv026b_36:Kreg KPTWDV026B Ionic Drive vac universal connector - 36 mm nominal]
// How this adaptor end fits the mating connection.
destinationFit = "inside"; // [inside:Adaptor goes inside, over:Adaptor goes over]
// Destination Inner Diameter — mating part ID; Custom/Stanley measured only. 0 = unknown.
destinationInnerDiameter = 101.6; // [0:0.1:300]
// Destination Outer Diameter — mating part OD; Custom/Stanley measured only. 0 = unknown.
destinationOuterDiameter = 107.6; // [0:0.1:300]
// Destination Length — straight engagement in mm, excluding Lead In.
destinationLength = 26; // [1:0.1:150]
// Destination Clearance — total diameter allowance in mm; gap per side is half this value.
destinationClearance = 0.4; // [0:0.05:3]
// Destination Preset Adjustment — correction in mm to selected preset ID/OD before Clearance; ignored for Custom.
destinationPresetAdjustment = 0; // [-30:0.05:30]

/* [Print settings] */
// Use nominal sizes when preset ID/OD is unknown. Disable to require documented dimensions.
allowNominalFallback = true;

// Wall Thickness — radial thickness in mm, including along the transition.
wallThickness = 3; // [0.5:0.1:10]
// Test pieces retain full engagement depth and the same print orientation.
outputMode = "adaptor"; // [adaptor:Full adaptor, both:Both test pieces, source:Source test piece, destination:Destination test piece]
// Lead In — axial and radial size of the 45-degree mouth chamfer in mm; added beyond Length. 0 disables; must be smaller than Wall Thickness.
leadIn = 0.6; // [0:0.1:3]
// Transition Length — axial height in mm. 0 = automatic; equal end ODs always have no transition.
transitionLength = 0; // [0:0.1:300]
// Transition Angle — angle from the vertical axis in degrees; used when Transition Length is 0.
transitionAngle = 26.565051177078; // [5:0.1:75]
// Use matching preview/export resolution when checking a fit visually.
previewSegments = 60; // [24:1:360]
// Test pieces and full adaptor use this same resolution on export.
renderSegments = 120; // [24:1:720]

/* [Hidden] */
$fn = $preview ? previewSegments : renderSegments;

function valid_fit(fit) = fit == "inside" || fit == "over";

// Records: [model ID, mating INNER diameter, mating OUTER diameter, nominal size, evidence].
// undef means unknown, never zero or the adaptor's wall thickness. Sources: docs/presets.md.
function connection_presets() = [
    ["custom", undef, undef, undef, "User measurement"],
    ["festool_ets", undef, undef, 27, "Nominal reference only; mating ID/OD not established"],
    ["festool_ts55_d27", undef, undef, 27, "Nominal reference only; mating ID/OD not established"],
    ["festool_ts55_d36", undef, undef, 36, "Nominal reference only; mating ID/OD not established"],
    ["festool_kapex_d36", undef, undef, 36, "Nominal reference only; mating ID/OD not established"],
    ["ryobi_pblcs300_125", undef, undef, 31.75, "Nominal reference only; mating ID/OD not established"],
    ["ryobi_pblcs300_1875", undef, undef, 47.625, "Nominal reference only; mating ID/OD not established"],
    ["ridgid_r4512", undef, undef, 101.6, "Nominal reference only; mating ID/OD not established"],
    ["dewalt_dwe7491rs", undef, undef, 63.5, "Nominal reference only; mating ID/OD not established"],
    ["dewalt_miter_150", undef, undef, 38.1, "Nominal reference only; mating ID/OD not established"],
    ["stanley_measured", undef, undef, undef, "User measurement"],
    ["pvc_sch40_4", 102.2604, 114.3, 101.6, "Charlotte Pipe BR-PK p28: nominal ID and specified OD"],
    ["pipe_4", undef, undef, 101.6, "Nominal reference only; mating ID/OD not established"],
    ["dust_4", undef, undef, 101.6, "Nominal reference only; mating ID/OD not established"],
    ["shopvac_125", undef, undef, 31.75, "Nominal reference only; mating ID/OD not established"],
    ["generic_1875", undef, undef, 47.625, "Nominal reference only; mating ID/OD not established"],
    ["generic_250", undef, undef, 63.5, "Nominal reference only; mating ID/OD not established"],
    ["festool_d27", undef, undef, 27, "Nominal reference only; mating ID/OD not established"],
    ["festool_d36", undef, undef, 36, "Nominal reference only; mating ID/OD not established"],
    ["ryobi_a32vh05", undef, undef, 47.625, "Nominal reference only; mating ID/OD not established"],
    ["stanley_sl18116p", undef, undef, 31.75, "Nominal reference only; mating ID/OD not established"],
    ["stanley_sl18191p", undef, undef, 47.625, "Nominal reference only; mating ID/OD not established"],
    ["ridgid_la2520", undef, undef, 63.5, "Nominal reference only; mating ID/OD not established"],
    ["ridgid_la2570", undef, undef, 47.625, "Nominal reference only; mating ID/OD not established"],
    ["dewalt_dxv09p", undef, undef, 47.625, "Nominal reference only; mating ID/OD not established"],
    ["milwaukee_0880", undef, undef, 31.75, "Milwaukee 0880-20 hose family; nominal only, mating ID/OD unknown"],
    ["milwaukee_0960", undef, undef, 31.75, "Milwaukee 0960-20 hose family; nominal only, mating ID/OD unknown"],
    ["milwaukee_0970", undef, undef, 31.75, "Milwaukee 0970-20 hose family; nominal only, mating ID/OD unknown"],
    ["milwaukee_0910", undef, undef, 47.625, "Milwaukee 0910-20 hose family; nominal only, mating ID/OD unknown"],
    ["milwaukee_0920", undef, undef, 47.625, "Milwaukee 0920-20 hose family; nominal only, mating ID/OD unknown"],
    ["milwaukee_0930", undef, undef, 63.5, "Milwaukee 0930-20 hose family; nominal only, mating ID/OD unknown"],
    ["milwaukee_2831_1875", undef, undef, 47.625, "Milwaukee 2831-20 lists 1-7/8 in hose compatibility; mating ID/OD unknown"],
    ["milwaukee_2648_125", undef, undef, 31.75, "Milwaukee 2648-20 supplied adapter hose compatibility; not bare port dimensions; mating ID/OD unknown"],
    ["milwaukee_2648_1875", undef, undef, 47.625, "Milwaukee 2648-20 supplied adapter hose compatibility; not bare port dimensions; mating ID/OD unknown"],
    ["milwaukee_2648_250", undef, undef, 63.5, "Milwaukee 2648-20 supplied adapter hose compatibility; not bare port dimensions; mating ID/OD unknown"],
    ["milwaukee_2837_125", undef, undef, 31.75, "Milwaukee 2837-20 supplied adapter hose compatibility; not bare port dimensions; mating ID/OD unknown"],
    ["milwaukee_2837_1875", undef, undef, 47.625, "Milwaukee 2837-20 supplied adapter hose compatibility; not bare port dimensions; mating ID/OD unknown"],
    ["milwaukee_2837_250", undef, undef, 63.5, "Milwaukee 2837-20 supplied adapter hose compatibility; not bare port dimensions; mating ID/OD unknown"],
    ["kreg_kptedge100b_125", undef, undef, 31.75, "Kreg Edge product FAQ lists 1-1/4 in dust port; mating ID/OD unknown"],
    ["kreg_kptwdv026b_125", undef, undef, 31.75, "Kreg vac universal connector compatibility with 1-1/4 in tool ports; mating ID/OD unknown"],
    ["kreg_kptwdv026b_36", undef, undef, 36, "Kreg vac universal connector compatibility with 36 mm tool ports; mating ID/OD unknown"]
];

function preset_record(model, catalog) =
    let(matches = [for (entry = catalog) if (entry[0] == model) entry])
    assert(len(matches) == 1, str("Unknown preset: ", model)) matches[0];

function measured_model(model) = model == "custom" || model == "stanley_measured";

function connection_dimensions(model, inner, outer, catalog) =
    let(entry = preset_record(model, catalog), measured = measured_model(model),
        id = measured ? (inner == 0 ? undef : inner) : entry[1],
        od = measured ? (outer == 0 ? undef : outer) : entry[2])
    assert(!measured || (is_num(inner) && inner >= 0 && is_num(outer) && outer >= 0),
           "Measured ID and OD must be nonnegative numbers; use zero for unknown")
    assert(is_undef(id) || (is_num(id) && id > 0), "Preset ID must be positive or undef")
    assert(is_undef(od) || (is_num(od) && od > 0), "Preset OD must be positive or undef")
    assert(is_undef(id) || is_undef(od) || od > id, "Mating outer diameter must be greater than inner diameter")
    [id, od];

function preset_diameter(model, inner, outer, fit, adjustment, allowNominal, catalog) =
    assert(valid_fit(fit), "Fit must be inside or over")
    assert(is_bool(allowNominal), "Allow nominal fallback must be true or false")
    assert(is_num(adjustment), "Preset adjustment must be numeric")
    let(entry = preset_record(model, catalog), dims = connection_dimensions(model, inner, outer, catalog),
        selected = fit == "inside" ? dims[0] : dims[1],
        fallback = is_undef(selected) && !measured_model(model) && allowNominal && !is_undef(entry[3]))
    assert(!is_undef(selected) || fallback,
           str(model, ": mating ", fit == "inside" ? "ID" : "OD",
               " is unknown. Choose Custom and enter your measured ID/OD, or enable nominal fallback for an illustrative build."))
    let(value = (fallback ? entry[3] : selected) + (measured_model(model) ? 0 : adjustment))
    assert(value > 0, "Adjusted mating diameter must be positive")
    assert(fallback || (fit == "inside" ? (is_undef(dims[1]) || value < dims[1]) :
                        (is_undef(dims[0]) || value > dims[0])),
           "Adjusted mating diameter conflicts with the other known dimension") value;

module preset_report(name, model, inner, outer, diameter, fit, catalog) {
    entry = preset_record(model, catalog);
    dims = connection_dimensions(model, inner, outer, catalog);
    selected = fit == "inside" ? dims[0] : dims[1];
    echo(str(name, " model=", model, ", mating ID=", is_undef(dims[0]) ? "unknown" : dims[0],
             ", mating OD=", is_undef(dims[1]) ? "unknown" : dims[1],
             ", selected ", fit == "inside" ? "ID" : "OD", "=", diameter, "; ", entry[4]));
    if (is_undef(selected))
        echo(str(name, ": UNVERIFIED nominal fallback used; this is not a measured ID or OD."));
}

// A complete connection travels as one record: [OD, straight length, fit, name].
function connection(diameter, length, fit, clearance, wall, name) =
    assert(valid_fit(fit), str(name, ": fit must be inside or over"))
    assert(is_num(diameter) && diameter > 0, str(name, ": measured diameter must be positive"))
    assert(is_num(length) && length > 0, str(name, ": engagement length must be positive"))
    assert(is_num(clearance) && clearance >= 0, str(name, ": clearance must be nonnegative"))
    assert(is_num(wall) && wall > 0, "Wall thickness must be positive")
    let(od = fit == "inside" ? diameter - clearance : diameter + clearance + 2 * wall)
    assert(od > 2 * wall, str(name, ": clearance and wall leave no positive bore"))
    [od, length, fit, name];

function transition_height(d1, d2, length, angle) =
    d1 == d2 ? 0 : length > 0 ? length : abs(d1 - d2) / (2 * tan(angle));

// One closed radial section avoids coincident Boolean cutter faces.
// Wall thickness is radial, including the taper, not normal to its slope.
function adaptor_profile(lower, upper, wall, chamfer, transition) =
    let(ro = lower[0] / 2, ri = ro - wall,
        so = upper[0] / 2, si = so - wall,
        shoulder = chamfer + lower[1],
        neck = shoulder + transition,
        height = neck + upper[1] + chamfer)
    [
        [ro - (lower[2] == "inside" ? chamfer : 0), 0],
        if (chamfer > 0) [ro, chamfer],
        [ro, shoulder],
        if (transition > 0) [so, neck],
        if (chamfer > 0) [so, height - chamfer],
        [so - (upper[2] == "inside" ? chamfer : 0), height],
        [si + (upper[2] == "over" ? chamfer : 0), height],
        if (chamfer > 0) [si, height - chamfer],
        if (transition > 0) [si, neck],
        [ri, shoulder],
        if (chamfer > 0) [ri, chamfer],
        [ri + (lower[2] == "over" ? chamfer : 0), 0]
    ];

// One mouth lead-in plus the FULL engagement length. Reflect the profile
// when the connection is at the top of the full adaptor to preserve orientation.
module connection_test(end, wall, chamfer, atBottom) {
    ro = end[0] / 2;
    ri = ro - wall;
    height = end[1] + chamfer;
    points = [
        [ro - (end[2] == "inside" ? chamfer : 0), 0],
        if (chamfer > 0) [ro, chamfer],
        [ro, height], [ri, height],
        if (chamfer > 0) [ri, chamfer],
        [ri + (end[2] == "over" ? chamfer : 0), 0]
    ];
    rotate_extrude(convexity = 10)
        polygon(atBottom ? points : [for (p = points) [p[0], height - p[1]]]);
}

// Reusable geometry API: complete connection records made by connection().
module pipeAdaptor(tool, vacuum, wall = 3, chamfer = 0.6,
                   transition = 0, angle = 26.565051177078, mode = "adaptor") {
    assert(is_num(wall) && wall > 0, "Wall thickness must be positive");
    assert(is_num(chamfer) && chamfer >= 0 && chamfer < wall,
           "Lead-in must be nonnegative and less than wall thickness");
    assert(is_num(transition) && transition >= 0, "Transition length must be nonnegative");
    assert(is_num(angle) && angle > 0 && angle < 90, "Transition angle must be between 0 and 90 degrees");
    assert(mode == "adaptor" || mode == "both" || mode == "source" || mode == "destination",
           "Output mode must be adaptor, both, source, or destination");
    for (end = [tool, vacuum]) {
        assert(len(end) == 4, "Use connection() to construct each end");
        assert(is_num(end[0]) && end[0] > 2 * wall, "Each OD must leave a positive bore");
        assert(is_num(end[1]) && end[1] > 0, "Each engagement length must be positive");
        assert(valid_fit(end[2]), "Each fit must be inside or over");
    }

    sourceAtBottom = tool[0] >= vacuum[0];
    lower = sourceAtBottom ? tool : vacuum;
    upper = sourceAtBottom ? vacuum : tool;
    taper = transition_height(lower[0], upper[0], transition, angle);
    height = lower[1] + upper[1] + taper + 2 * chamfer;

    for (end = [tool, vacuum])
        echo(str(end[3], ": OD=", end[0], ", ID=", end[0] - 2 * wall,
                 ", straight engagement=", end[1], ", fit=", end[2]));
    echo(str("Bottom=", lower[3], ", transition=", taper, ", total height=", height,
             ", radial wall=", wall, ", segments=", $fn, ", mode=", mode));
    if (lower[0] == upper[0] && transition > 0)
        echo("Equal diameters: transition override ignored; straight coupler generated.");
    if (mode == "adaptor")
        rotate_extrude(convexity = 10)
            polygon(adaptor_profile(lower, upper, wall, chamfer, taper));
    else {
        // Both: source on the left, destination on the right, with a 10 mm gap.
        if (mode == "both" || mode == "source")
            connection_test(tool, wall, chamfer, sourceAtBottom);
        if (mode == "both" || mode == "destination")
            translate([mode == "both" ? (tool[0] + vacuum[0]) / 2 + 10 : 0, 0, 0])
                connection_test(vacuum, wall, chamfer, !sourceAtBottom);
        echo("Test pieces omit the central transition; their mouths match full-adaptor orientation.");
    }
}

assert(is_num(previewSegments) && previewSegments >= 24 && floor(previewSegments) == previewSegments,
       "Preview segments must be an integer of at least 24");
assert(is_num(renderSegments) && renderSegments >= 24 && floor(renderSegments) == renderSegments,
       "Render segments must be an integer of at least 24");

sourceMatingDiameter = preset_diameter(sourceModel, sourceInnerDiameter, sourceOuterDiameter, sourceFit, sourcePresetAdjustment, allowNominalFallback, connection_presets());
destinationMatingDiameter = preset_diameter(destinationModel, destinationInnerDiameter, destinationOuterDiameter, destinationFit, destinationPresetAdjustment, allowNominalFallback, connection_presets());
preset_report("Source", sourceModel, sourceInnerDiameter, sourceOuterDiameter, sourceMatingDiameter, sourceFit, connection_presets());
preset_report("Destination", destinationModel, destinationInnerDiameter, destinationOuterDiameter, destinationMatingDiameter, destinationFit, connection_presets());

pipeAdaptor(
    connection(sourceMatingDiameter, sourceLength, sourceFit, sourceClearance, wallThickness, "Source"),
    connection(destinationMatingDiameter, destinationLength, destinationFit, destinationClearance, wallThickness, "Destination"),
    wallThickness, leadIn, transitionLength, transitionAngle, outputMode
);

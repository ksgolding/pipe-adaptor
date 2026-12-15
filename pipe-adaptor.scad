// Pipe adaptor. All dimensions are in mm. Pipe Fit describes where the adaptor sits.

/* [Source] */
// Inner fits inside the port (fixed adaptor OD). Outer fits around it (fixed adaptor ID).
sourcePipeFit = "outer"; // [inner:Inner, outer:Outer]
// Measure the source port's ID for Inner or OD for Outer, in mm.
sourcePipeDiameter = 46.6; // 0.001

/* [Destination] */
// Inner fits inside the port (fixed adaptor OD). Outer fits around it (fixed adaptor ID).
destinationPipeFit = "inner"; // [inner:Inner, outer:Outer]
// Measure the destination port's ID for Inner or OD for Outer, in mm.
destinationPipeDiameter = 101.6; // 0.001

/* [Print settings] */
// Source Length - straight engagement in mm, excluding Lead In.
sourceLength = 26; // [1:0.1:150]
// Destination Length - straight engagement in mm, excluding Lead In.
destinationLength = 26; // [1:0.1:150]
// Wall Thickness — radial thickness in mm, including along the transition.
wallThickness = 3; // [0.5:0.1:10]
// Use Fit Gauge to compare sizes, then a full-depth test piece to confirm engagement.
outputMode = "adaptor"; // [adaptor:Full adaptor, both:Both test pieces, source:Source test piece, destination:Destination test piece, gauge:Fit Gauge]
// Lead In — axial and radial size of both 45-degree mouth chamfers in mm; added beyond Length. 0 disables; must be less than half Wall Thickness.
leadIn = 0.6; // [0:0.1:3]
// Transition Length — axial height in mm. 0 = automatic; equal end ODs always have no transition.
transitionLength = 0; // [0:0.1:300]
// Transition Angle — angle from the vertical axis in degrees; used when Transition Length is 0.
transitionAngle = 26.565051177078; // [5:0.1:75]
// Use matching preview/export resolution when checking a fit visually.
previewSegments = 60; // [24:1:360]
// Test pieces and full adaptor use this same resolution on export.
renderSegments = 120; // [24:1:720]

/* [Fit Gauge] */
// Use this end's Pipe Fit and Pipe Diameter. See docs/reference.md for starting sizes by model.
gaugeEnd = "source"; // [source:Source, destination:Destination]
// Number of labelled rings. Select one to print just the centre size.
gaugeCount = 5; // [1,3,5,7,9]
// Difference in diameter between adjacent rings, in mm.
gaugeStep = 0.25; // [0.01:0.01:2]
// Total ring height in mm, including the lead-in.
gaugeHeight = 8; // [4:0.5:20]

/* [Hidden] */
$fn = $preview ? previewSegments : renderSegments;

function valid_fit(fit) = fit == "inner" || fit == "outer";

// Connection record: [printed OD, straight length, fit, name].
function connection(diameter, length, fit, wall, name) =
    assert(valid_fit(fit), str(name, ": pipe fit must be inner or outer"))
    assert(is_num(diameter) && diameter > 0, str(name, ": pipe diameter must be positive"))
    assert(is_num(length) && length > 0, str(name, ": engagement length must be positive"))
    assert(is_num(wall) && wall > 0, "Wall thickness must be positive")
    let(od = fit == "inner" ? diameter : diameter + 2 * wall)
    assert(od > 2 * wall, str(name, ": Inner fit needs a diameter greater than twice the wall thickness"))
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
        [ro - chamfer, 0],
        if (chamfer > 0) [ro, chamfer],
        [ro, shoulder],
        if (transition > 0) [so, neck],
        if (chamfer > 0) [so, height - chamfer],
        [so - chamfer, height],
        [si + chamfer, height],
        if (chamfer > 0) [si, height - chamfer],
        if (transition > 0) [si, neck],
        [ri, shoulder],
        if (chamfer > 0) [ri, chamfer],
        [ri + chamfer, 0]
    ];

// One mouth lead-in plus the requested straight length. Reflect the profile
// when the connection is at the top of the full adaptor to preserve orientation.
module connection_test(end, wall, chamfer, atBottom) {
    ro = end[0] / 2;
    ri = ro - wall;
    height = end[1] + chamfer;
    points = [
        [ro - chamfer, 0],
        if (chamfer > 0) [ro, chamfer],
        [ro, height], [ri, height],
        if (chamfer > 0) [ri, chamfer],
        [ri + chamfer, 0]
    ];
    rotate_extrude(angle = 360, convexity = 10)
        polygon(atBottom ? points : [for (p = points) [p[0], height - p[1]]]);
}

// Label the input diameter on a low tab. Its inner edge stays outside the bore.
module gauge_ring(end, diameter, wall, chamfer) {
    radius = end[0] / 2;
    // Put a polygon vertex at the tab even with a low, odd segment count.
    rotate([0, 0, -90]) connection_test(end, wall, chamfer, false);
    translate([0, -radius, 0])
        difference() {
            translate([-11, -9, 0]) cube([22, 9 + wall / 2, 1.6]);
            translate([0, -4.5, 1])
                linear_extrude(0.8)
                    text(str(diameter), size = 3.5, font = "Liberation Sans:style=Bold",
                         halign = "center", valign = "center", $fn = 16);
        }
}

module fit_gauge(diameter, fit, count, step, height, wall, chamfer) {
    assert(is_num(count) && count >= 1 && count <= 9 && count % 2 == 1,
           "Gauge Count must be 1, 3, 5, 7 or 9");
    assert(is_num(step) && step >= 0.01 && step <= 2, "Gauge Step must be 0.01 to 2 mm");
    assert(is_num(height) && height >= 4 && height <= 20, "Gauge Height must be 4 to 20 mm");
    assert(is_num(chamfer) && chamfer >= 0 && 2 * chamfer < wall && height > chamfer + 1.6,
           "Lead In must be less than half the wall and leave space above the gauge tab");
    assert(is_num(diameter) && diameter > 0, "Gauge centre diameter must be positive");
    mid = (count - 1) / 2;
    sizes = [for (i = [0:count-1]) diameter + (i - mid) * step];
    rings = [for (d = sizes) connection(d, height - chamfer, fit, wall, "Gauge")];
    largest = rings[count-1][0];
    cols = ceil(sqrt(count));
    for (i = [0:count-1]) {
        echo(str("Gauge ", i + 1, ": ", fit, " ", sizes[i], " mm, OD=", rings[i][0],
                 ", ID=", rings[i][0] - 2 * wall));
        translate([(i % cols) * (max(largest, 22) + 4), -floor(i / cols) * (largest + 13), 0])
            gauge_ring(rings[i], sizes[i], wall, chamfer);
    }
}

// Reusable geometry API: complete connection records made by connection().
module pipeAdaptor(tool, vacuum, wall = 3, chamfer = 0.6,
                   transition = 0, angle = 26.565051177078, mode = "adaptor") {
    assert(is_num(wall) && wall > 0, "Wall thickness must be positive");
    assert(is_num(chamfer) && chamfer >= 0 && 2 * chamfer < wall,
           "Lead-in must be nonnegative and less than half the radial wall thickness");
    assert(is_num(transition) && transition >= 0, "Transition length must be nonnegative");
    assert(is_num(angle) && angle > 0 && angle < 90, "Transition angle must be between 0 and 90 degrees");
    assert(mode == "adaptor" || mode == "both" || mode == "source" || mode == "destination",
           "Output mode must be adaptor, both, source, or destination");
    for (end = [tool, vacuum]) {
        assert(len(end) == 4, "Use connection() to construct each end");
        assert(is_num(end[0]) && end[0] > 2 * wall, "Each OD must leave a positive bore");
        assert(is_num(end[1]) && end[1] > 0, "Each engagement length must be positive");
        assert(valid_fit(end[2]), "Each fit must be inner or outer");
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

if (outputMode == "gauge") {
    assert(gaugeEnd == "source" || gaugeEnd == "destination", "Choose Source or Destination for Gauge End");
    useSource = gaugeEnd == "source";
    fit_gauge(useSource ? sourcePipeDiameter : destinationPipeDiameter,
              useSource ? sourcePipeFit : destinationPipeFit,
              gaugeCount, gaugeStep, gaugeHeight, wallThickness, leadIn);
} else
    pipeAdaptor(
        connection(sourcePipeDiameter, sourceLength, sourcePipeFit, wallThickness, "Source"),
        connection(destinationPipeDiameter, destinationLength, destinationPipeFit, wallThickness, "Destination"),
        wallThickness, leadIn, transitionLength, transitionAngle, outputMode
    );

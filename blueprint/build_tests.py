#!/usr/bin/env python3
"""Chapter 2: the build tests and specification sheets of the proposed 17 nm machine, kept as data.

Writes BUILD_TESTS.md and the specification-sheet section of BLUEPRINT.md, and refuses to
write anything if an unverified ledger row or a budget allowance that the design rests on
has no build test. A build test is the feedback hook: an engineer's result is reported
against a BT number, which maps to the ledger rows and budget rows listed with it.
Level: what to test and the pass mark. No process recipes."""
import csv, sys, re
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'

# every unverified or merely reported ledger row the 17 nm design rests on
NEED_ROWS = ["E1", "E5", "E14", "E15", "E16", "E22", "E24", "E26", "G1", "G3", "G4", "G5", "G6", "G7", "G8", "G9", "H4", "H5", "H6", "H8", "J3", "J4", "J8"]
# every allowance in the budget tables of BLUEPRINT.md
NEED_ALLOW = ["light:illuminator mirrors 67%", "light:illuminator geometry 66%", "light:mask 65%", "light:projection mirrors 67%", "light:colour 0.80", "light:hydrogen 0.97", "light:scatter 0.95", "light:dose margin 0.90", "light:source 300 W",
  "throughput:exchange 4 s", "throughput:20 m/s2 and 26 ms",
  "wavefront:substrate figure 0.035", "wavefront:coating evenness 0.02", "wavefront:polarisation 0.024", "wavefront:alignment residual 0.05", "wavefront:drift 0.035", "wavefront:heat 0.035", "wavefront:sensor 0.02",
  "placement:fixed 0.59 per machine", "placement:bow by mirror movements", "heat:load steady per mirror", "heat:hot figure", "frame:sensor 4 pm", "frame:mounts 5.6 pm", "frame:calibration every lot", "wafer heating:removal matched 5%",
  "focus:height 20", "focus:flatness 30", "focus:table 15", "focus:mask 1", "focus:mirror drift 10", "focus:heat 15", "focus:best focus 15",
  "overlay:wafer table 0.19", "overlay:mask table 0.19", "overlay:wafer heating 0.20", "overlay:mirror heating 0.11", "overlay:focus slide 0.03", "overlay:pole balance 0.054", "overlay:mirror drift 0.20", "overlay:wafer alignment 0.20", "overlay:mask height 0.19", "overlay:wafer clamp 0.20", "overlay:mask heating 0.20", "overlay:frame 0.10", "overlay:mask alignment 0.10", "overlay:independence", "light:reserve counted once as margin",
  "dose:pulse noise 1.5%", "dose:energy sensor 0.2%", "linewidth:uniformity 0.5%", "linewidth:flare 0.5%", "linewidth:blur 3 nm", "image:steepness 2.46", "image:flare 5%", "image:mid-scale roughness 0.10", "image:pole balance 2%", "image:jitter 0.2", "vacuum:particles without a membrane"]

BT = [  # title, settles (rows), allowances, test article, measure, pass, if it fails
 ("Illuminator geometric efficiency", ["G5", "G4", "H4", "G9"], ["light:illuminator geometry 66%", "light:reserve counted once as margin"],
  "First a ray-traced model of a facet illuminator filling a 26 x 1 mm arc with two poles (13% of the pupil) from a 0.2 mm, 5 sr source; then a bench mock-up at a convenient wavelength.",
  "Fraction of the light entering the illuminator that lands inside the arc and inside the poles, mirror reflectivity excluded.",
  "At least 66% (at least 43% if the coatings reach 70%).",
  "Wafer power and speed fall in proportion (1.0 W gives 118 wafers/hour). The 20% source reserve is this budget's only margin and is counted once (G9): a geometry of 54% spends all of it and still gives 135 wafers/hour; below that the requirement is missed."),
 ("Mirror figure and a test accurate enough to prove it", ["E14", "E22", "J3", "J4"], ["wavefront:substrate figure 0.035", "image:mid-scale roughness 0.10"],
  "One off-axis aspheric mirror of the largest size in the prescription (cut from a 0.72 m parent), in the real substrate material.",
  "Surface figure by two independent interferometric methods, each with a stated absolute accuracy. No such single-mirror test at this level is published: the 0.038 nm figure in this dossier (J2) is the accuracy of a whole system's wavefront at a small aperture.",
  "Figure of the bare substrate 0.035 nm RMS or better (0.04 nm for the finished, coated mirror: BT-23); the two methods agree to 0.02 nm. Mid-scale roughness 0.10 nm RMS or better, measured on the same mirror (the one maker's report on file gives 0.13).",
  "At 0.05 nm for the finished mirror the sharpness budget keeps 8% instead of 22%. At 0.06 nm the total is 0.32 nm and the 0.30 nm target is missed. Pattern position is a separate matter and is already not met at 0.04 nm (BT-06)."),
 ("Mirror heat: a steady load and a hot figure", ["H8", "H6", "H5"], ["wavefront:heat 0.035", "focus:heat 15", "heat:load steady per mirror", "heat:hot figure", "overlay:mirror heating 0.11"],
  "A substrate of the mirror glass 50 mm thick, cooled at the back, in vacuum; a heater that lays down the two-spot pattern of the matched poles at 1 to 6 W, and a second set that fills in the same pattern when the first is switched off.",
  "Surface shape by interferometry, tilt and focus removed, while the patterned load is switched on and off and changed by a known few percent; the surface temperature map; the glass's zero-expansion temperature.",
  "With the fill-in heaters holding the absorbed pattern constant the surface changes by no more than the mirror's share of the 0.035 nm (first mirror: 0.010 nm of surface) while the light is switched. The model says this needs the absorbed power steady to 0.11 W of 5.9 on the first mirror and 0.06 W on the second at the upper loads, 0.26 W of 1.5 at the lower (heat/mirror.py). The shape frozen in at full load is measured and compared with the model's 0.27 to 4.1 nm of wavefront.",
  "Without heaters the model gives 0.34 to 5.1 nm of wavefront coming and going with the light, 10 to 146 times the allowance: glass and back-cooling alone do not meet it. If the heaters cannot hold the pattern, the choices are less absorbed power (lower throughput), cooling nearer the surface, or a larger heat allowance taken from the sharpness margin. A frozen-in shape of nanometres ties each mirror's figure to one pole setting."),
 ("Light budget, element by element", ["G5", "E1", "H4"], ["light:illuminator mirrors 67%", "light:mask 65%", "light:projection mirrors 67%", "light:colour 0.80", "light:scatter 0.95", "light:hydrogen 0.97"],
  "Coated witness samples for each mirror type at its angle of incidence; a mask blank; a gas cell.",
  "Reflectivity across the source's band with a calibrated reflectometer; scatter outside the image cone; transmission of 5 m of hydrogen at 5 Pa.",
  "Mirrors 67% each, mask clear area 65%, colour factor 0.80, scatter 0.95, gas 0.97: product without the illuminator's geometry at least 0.79%.",
  "Each point of shortfall is a point of wafer power. The source reserve is the budget's only margin and is counted once (G9): a shortfall here spends it too."),
 ("Source", ["G1", "G7", "E15", "G5"], ["light:source 300 W", "light:dose margin 0.90", "dose:pulse noise 1.5%"],
  "The source itself, at its maker's acceptance test.",
  "In-band power at the doorway; repetition rate; pulse-to-pulse energy; plasma size; all over hours, not minutes.",
  "300 W in band available, 250 W used; 50 kHz; pulse noise 1.5% (1 sigma) or better; plasma no larger than 0.2 mm (0.4 mm still fits the poles).",
  "Below 250 W usable, throughput falls in proportion. Pulse noise of 2% takes dose repeatability from 0.39% to 0.48% of an allowed 0.5%."),
 ("As-built placement of the finest lines, and the bow that corrects part of it", ["E24", "E26", "E14"], ["placement:fixed 0.59 per machine", "placement:bow by mirror movements", "wavefront:alignment residual 0.05"],
  "The first assembled projection optics with its wavefront sensor and mirror adjusters, and test masks with 17 nm and 34 nm lines beside coarse marks.",
  "Wavefront in the machine at nine points along the strip, kind by kind; the printed position of the lines against the coarse marks along the strip, compared with what blueprint/imaging/shift17.py predicts; then the same after the mirrors are moved to add a bow, with the wavefront measured again.",
  "Prediction and print agree to 0.1 nm. After an offset, a rotation and a bow, 17 nm lines sit within 0.20 nm (1 sigma) along the strip on one machine, and 34 nm lines within 0.08 nm of them; the mirror movements (up to about 2 micro-radians and 2 micrometres) add no measurable wavefront error.",
  "This is the term that leaves two machines with no margin: 0.20 nm per machine is 0.59 nm at 3 sigma, and two machines then reach 1.18 of 1.18 nm. If the bow cannot be set, the figure is 0.27 nm per machine and two machines miss the target (1.4 nm). Nothing in this design corrects the rest: that needs masks written for one machine, mirrors about three times better, or a mirror whose shape can be adjusted in place."),
 ("In-machine wavefront sensor", ["G6", "E14"], ["wavefront:sensor 0.02"],
  "The image and wavefront sensor on the wafer table, with a reference optic.",
  "Repeatability of the measured wavefront over days, kind by kind, and against a deliberately introduced known change.",
  "Repeatable to 0.02 nm RMS.",
  "The sensor is the only way to know a machine's as-built pattern shift (BT-06). At 0.04 nm its error alone leaves the predicted pattern position uncertain by 0.07 nm (1 sigma)."),
 ("Mirror mounts and position sensors", ["G6", "G8", "E26"], ["overlay:mirror drift 0.20", "wavefront:drift 0.035", "focus:mirror drift 10", "frame:sensor 4 pm", "frame:calibration every lot"],
  "A dummy of the last mirror on its real mount, with six-axis sensors, on a piece of the sensor frame, in vacuum.",
  "Position against the frame over one lot, 11 minutes, under the floor vibration and table reaction forces of the real machine; each sensor's drift over the same time against an independent reference.",
  "Sideways 0.02 nm and tilt 0.04 nrad held for one lot (the tightest mirror: 0.70 of D8's figures, since the overlay row is 0.20 nm); each sensor steady to 4 pm at the mirror's edge over that time.",
  "The mirror-drift row grows; doubling it takes the margin on one machine from 21% to 8%. Calibrating every wafer instead of every lot loosens the drift part about 25 times, at a cost in throughput."),
 ("Sensor frame", ["G6", "G8"], ["overlay:frame 0.10", "frame:mounts 5.6 pm"],
  "The frame, or a full-length section of it, with its temperature control.",
  "Length change and temperature between alignments; movement of one mirror's sensor mounts against each other over one lot.",
  "0.10 nm over 0.5 m (mean temperature within 10 mK at 20 ppb/K); a mirror's sensor mounts steady against each other to 5.6 pm over one lot, which over 0.5 m at 20 ppb/K is a temperature difference steady to 0.6 mK.",
  "A shorter interval between calibrations, at a cost in throughput, or a frame material of lower expansion."),
 ("Wafer table", ["E16", "G3"], ["overlay:wafer table 0.19", "focus:table 15", "throughput:20 m/s2 and 26 ms", "image:jitter 0.2"],
  "The wafer stage with its real mass, motors and sensors, in six axes.",
  "Position error against the frame from the moment exposure starts, during scans at 0.25 m/s with 20 m/s2 reversals.",
  "0.19 nm in plane, 0.2 nm of jitter and 15 nm vertically for every point that enters the strip 16 ms or more after the end of acceleration; moving mass known to the feedforward to 0.03%; resonances at 1 kHz or above, known to 1%.",
  "A longer settling time: each extra 10 ms per field costs about 5 wafers/hour."),
 ("Mask table and mask height", ["E16"], ["overlay:mask table 0.19", "overlay:mask height 0.19", "focus:mask 1"],
  "The mask stage at four times the wafer's speed, with a clamped mask.",
  "Position error at wafer scale; height of the patterned surface over the lit strip.",
  "0.19 nm at wafer scale; height of the patterned surface within 11 nm.",
  "At 16 nm, the earlier allowance, the margin on one machine falls from 21% to 17%."),
 ("Wafer heating and the cooling plates", ["E5", "E15", "H6", "E16"], ["overlay:wafer heating 0.20", "wafer heating:removal matched 5%"],
  "A wafer on the real table under a heat load equal to 20 mJ/cm2 at 0.25 m/s, with two cooled plates 2.5 mm long beside the strip.",
  "In-plane movement of marks during and after a field, before and after the per-field correction.",
  "0.20 nm left after correction, which needs the heat the plates remove matched to the dose within about 5%. With 400 Pa in a 0.1 mm gap the plates sit 11 to 22 K below the wafer, depending on how fully the gas takes up each wall's temperature (heat/plates17.py); the gas must not disturb the vacuum elsewhere.",
  "Without plates the simulation leaves 0.92 nm, which by itself is 78% of the overlay target: the machine then needs a lower dose rate or a better model."),
 ("Mask heating and its correction", ["H6", "H5", "E16"], ["overlay:mask heating 0.20"],
  "A mask blank on its clamp under 5 to 20 W of absorbed heat on the pattern area.",
  "Front and back temperature; pattern movement at the field edge, before and after a correction computed from temperature.",
  "Front no more than 7 K above the back; 0.20 nm left at the wafer after correction.",
  "A lower-expansion mask substrate, or a membrane-free mask kept cooler by gas, or a larger row."),
 ("Wafer clamp", ["E16"], ["overlay:wafer clamp 0.20", "focus:flatness 30"],
  "The wafer table's clamp with real wafers, loaded repeatedly.",
  "Clamped wafer shape; in-plane distortion between loads.",
  "Burl heights matched to 2.6 nm over 5 mm or repeatable to that; flatness within the 26 x 1 mm strip 30 nm.",
  "Flatness of 45 nm takes focus from 46 to 57 nm, still inside 70 but with 19% to spare instead of 35%."),
 ("Alignment on real marks", ["E16", "G6"], ["overlay:wafer alignment 0.20", "overlay:mask alignment 0.10"],
  "The alignment sensor on wafers that have been through film deposition and polishing; the mask alignment sensor.",
  "Mark position against an independent measurement.",
  "0.20 nm per wafer; 0.4 nm at the mask.",
  "More marks per wafer, at a cost in time per wafer."),
 ("Height sensing and best focus", ["E14", "G6"], ["focus:height 20", "focus:best focus 15"],
  "The level sensor on product-like wafers; the image sensor.",
  "Measured height against an independent height map; repeatability of the best-focus setting.",
  "20 nm and 15 nm.",
  "The focus budget has 35% to spare with every allowance on; either can double and the total stays inside 70 nm."),
 ("Dose control and evenness", ["E15"], ["dose:energy sensor 0.2%", "linewidth:uniformity 0.5%", "linewidth:flare 0.5%", "image:flare 5%", "image:pole balance 2%", "overlay:pole balance 0.054"],
  "The illuminator and projection optics with an energy sensor and a dose sensor at the wafer.",
  "Dose repeatability point to point; evenness along the 26 mm strip; flare, measured with a dark test pattern of stated size; the brightness of the two poles.",
  "Dose 0.5% (3 sigma); evenness 0.5%; flare 5% or less; the two poles equal to 2%.",
  "The line-width budget uses 43% of its allowance, so dose and evenness can roughly double. Flare is different: at 8.5% the focus range falls from 140 to 90 nm and the focus budget no longer closes."),
 ("The image itself", ["E15", "E14"], ["image:steepness 2.46", "linewidth:blur 3 nm"],
  "The assembled optics, a test mask and a resist.",
  "17 nm lines and spaces printed through focus with matched poles; resist blur measured separately.",
  "Lines resolved with steepness-equivalent line-width behaviour over 130 nm of focus; blur 3 nm or less.",
  "A blur of 4 nm leaves a steepness of 1.87: the design then needs a different resist or accepts a threshold below 2."),
 ("Focus sliding other line widths", ["E16"], ["overlay:focus slide 0.03"],
  "Test masks with 17 to 34 nm lines, printed at set focus offsets.",
  "Pattern position against focus for each line width.",
  "No more than 0.6 thousandths of a nm per nm for 17 nm lines (0.03 nm at 46 nm of focus error); no more than 5.1 thousandths for 34 nm lines (0.23 nm, which is stated outside the 17 nm lines' budget).",
  "Poles chosen for the layer's mix of line widths instead of one width, at some cost in steepness."),
 ("Throughput", ["G5", "G7", "G9"], ["throughput:exchange 4 s", "throughput:20 m/s2 and 26 ms"],
  "The two tables and the wafer handler.",
  "Time per field and time to exchange wafers over a full lot.",
  "234 ms per field at 20 mJ/cm2 and 4 s per exchange: 136 wafers/hour at 1.30 W.",
  "Each extra second of exchange costs about 5 wafers/hour."),
 ("Overlay as a whole, and whether the rows are independent", ["E16", "E26"], ["overlay:independence"],
  "Two machines, or one machine against itself over days, with reference wafers.",
  "Machine-to-machine overlay; and each row varied on purpose to see whether errors add in quadrature.",
  "Two layers on one machine 0.83 nm or better (target 1.05); between two machines 1.18 nm or better; rows add as independent.",
  "If rows add partly in step the budget fails: the plain sum of one exposure is 1.96 nm. The largest correlated pair must then be found and removed by design."),
 ("Vacuum, hydrogen and particles on a mask with no membrane", ["G3"], ["vacuum:particles without a membrane"],
  "The mask compartment and mask handling path.",
  "Particles of 50 nm and larger added to a mask per load and per day of use.",
  "None on the pattern area over an agreed number of loads; the number is the mask owner's to set.",
  "A protective membrane, which costs 19% of the light (H1). That needs 23% more source and does not fit inside the source reserve of 20%, which is the light budget's only margin (G9): throughput falls to 122 wafers/hour."),
 ("Coatings as a source of figure error", ["J8", "G5"], ["wavefront:coating evenness 0.02", "wavefront:polarisation 0.024"],
  "Coated witness mirrors, and one full-size substrate of the fifth mirror's shape carrying its graded coating.",
  "Figure before and after coating (the difference is the coating's); reflectivity and reflected phase for both polarisations across the mirror, at the angles at which it is used.",
  "Added figure 0.02 nm RMS or better once tilt and focus are removed, which asks for layer thickness within 1 part in 12,000 of the intended profile; over the six mirrors the two polarisations' wavefronts differ by no more than 0.05 nm RMS.",
  "At 0.04 nm of added figure per coating the finished mirror is 0.053 nm and the sharpness budget keeps 4% (BT-02)."),
]
SHEETS = [  # subsystem, design choice, numbers (with ledger ids), acceptance test, BT numbers
 ("Source", "Tin laser-produced plasma, light collected over 5 sr to a doorway.", "300 W in band at the doorway available, 250 W used (G1, G7); 50 kHz; pulse noise 1.5%, 1 sigma (E15); plasma no larger than 0.2 mm (G5); a tenth held back for dose control (G5).", "Maker's acceptance run of several hours at 250 W with the pulse statistics recorded.", [5]),
 ("Illuminator", "Field-facet mirror with tiltable facets, pupil-facet mirror, two transfer mirrors; two poles matched to the pattern.", "Fills a 26 x 1 mm arc at the wafer; poles 13% of the pupil; geometric efficiency 66% or more (G5); mirrors 67% (G5); evenness along the strip 0.5% (E15); the two poles equal to 2% (E22).", "Efficiency, evenness and pupil shape measured at the mask plane.", [1, 4, 17]),
 ("Mask and mask table", "Reflective mask lit at 3.86 degrees, no membrane; table at four times wafer speed; mask cooled through its back.", "Clear-area reflectivity 65% (G5); pattern height within 11 nm (E26); table error 0.19 nm at wafer scale (E4, E16); substrate 5 ppb/K, front no more than 7 K above back, 0.20 nm after correction (H6); alignment 0.4 nm at the mask (G6).", "Table error and mask height measured under scan; heated-mask pattern movement before and after correction.", [4, 11, 13, 15, 22]),
 ("Projection optics", "Six mirrors, ring field, NA 0.25, fourfold reduction: the prescription in optics/hudyma_reopt_na025_ring1mm.json.", "Design residual 0.04-0.10 nm over a 1 mm strip (D7); six finished mirrors at 0.04 nm figure over all the area the strip uses, piston, tilt and power removed, of which the substrate 0.035 and the coating 0.02 (E14, J8, E25); coatings graded for each mirror's angles, 13 nm thicker at one edge of the fifth mirror (J7); total wavefront 0.23 of an allowed 0.30 nm (E14); flare 5%, which asks for mid-scale roughness of 0.10 nm (E22); reflectivity 67% each (G5). Placement of 17 nm lines as built: 0.18-0.20 nm (1 sigma) along the strip after an offset, a rotation and a bow set by mirror movements; nothing corrects the rest (E25).", "Wavefront of the assembled optics at wavelength at nine points along the strip, kind by kind: 0.30 nm RMS or better.", [2, 4, 6, 18, 23]),
 ("Mirror mounts, sensors and heat", "Each mirror held and measured against the sensor frame in six axes; heaters keep the heat on each mirror constant and even.", "Per mirror between calibrations: sideways 0.02-0.36 nm, tilt 0.04-0.16 nrad, along the axis 0.3-4.0 nm (0.70 of D8, for an overlay row of 0.20 nm; E26); each position sensor steady to 4 pm at the mirror's edge over one lot, 11 minutes, after which the image position is re-measured (G8); wavefront drift 0.035 nm (E14); heat 0.035 nm for all six mirrors together, shared by absorbed power; fill-in heaters hold each mirror's absorbed pattern steady to 0.06-0.26 W on the first two mirrors, and each mirror is figured for its hot state (H7, H8).", "Mirror dummy held to its tolerance for one lot under real disturbances; heated-substrate shape change with the heaters working.", [3, 7, 8]),
 ("Wafer table", "Coarse and fine stage, six axes, measured against the frame; two tables so that one is measured while the other is exposed.", "0.25 m/s at 20 mJ/cm2, 20 m/s2, 10 ms allowed for jerk and 16 ms for settling (G5); 0.19 nm in plane from 16 ms after the end of acceleration, with the moving mass known to 0.03% (E19; simulated: 0.18); 15 nm vertically (E14); 300 Hz loop at 20 kHz, resonances at 1 kHz or above known to 1% (E4).", "Error against the frame during a full wafer of scans.", [10, 20]),
 ("Wafer clamp and cooling plates", "Burl clamp; two cooled plates either side of the lit strip with gas in the gap.", "Burl heights to 2.6 nm over 5 mm (E16); flatness in the strip 30 nm (E14); plates 2.5 mm long, 11 to 22 K below the wafer with 400 Pa in a 0.1 mm gap, heat removal matched to the dose within 5% (H9, E3); 0.20 nm left after per-field correction (E15, E16).", "Mark movement on a heated wafer before and after correction; clamped-wafer shape.", [12, 14]),
 ("Sensor frame and measurement", "One low-expansion frame carrying the optics' reference and every sensor.", "0.5 m at 20 ppb/K: mean temperature to 10 mK, 0.10 nm (G6, E26); temperature differences steady to 0.6 mK and each mirror's sensor mounts to 5.6 pm over one lot (G8); mirror sensors 4 pm (G8); tables to 0.06 nm at 20 kHz (G6); alignment 0.20 nm (E26); level sensor 20 nm, best focus 15 nm (E14); wavefront sensor repeatable to 0.02 nm (E14, G6).", "Each sensor against an independent reference; frame length against temperature.", [7, 9, 15, 16]),
 ("Vacuum and cleanliness", "Hydrogen at about 5 Pa around the optics; a mask without a membrane.", "Hydrogen transmits 97% over 5 m (H1, G5); a 50 nm particle on the mask prints (H1). Contamination rate and optics lifetime are NOT specified here: no number for them exists in this dossier.", "Gas transmission; particles added per mask load.", [4, 22]),
 ("Dose, image and overlay as a system", "Dose set by pulse count through a graded strip; image and overlay verified on wafers.", "200 pulses per point; dose 0.39% of an allowed 0.5% (E15); line width 0.15 of 0.34 nm (E15); with every allowance on, steepness 2.16 in focus and above 2.0 over 140 nm of focus (5th percentile; E21, E22), provided the resist's blur is 3 nm or less; focus errors 46 nm (E14); overlay on one convention (E26): 0.83 of 1.05 nm between two layers on one machine, 1.14-1.18 of 1.18 nm between two machines, where each machine adds a fixed 0.55-0.59 nm for 17 nm lines (E25); 136 wafers/hour against a requirement of 135, with the source's reserve as the only margin (G5, G9).", "Printed 17 nm lines through focus and dose; machine-to-machine overlay on reference wafers.", [17, 18, 19, 21]),
]
def main(write=True):
    rows = {r[0]: r for r in csv.reader(open(HERE + '/../claim_ledger.csv', encoding='utf-8', newline=''))}
    cov_r = {r: [] for r in NEED_ROWS}; cov_a = {a: [] for a in NEED_ALLOW}; bad = []
    for i, (title, rs, al, *_ ) in enumerate(BT, 1):
        for r in rs:
            if r not in rows: bad.append("BT-%02d cites ledger row %s, which does not exist" % (i, r))
            if r in cov_r: cov_r[r].append(i)
        for a in al:
            if a not in cov_a: bad.append("BT-%02d names allowance '%s', which is not in the list" % (i, a))
            else: cov_a[a].append(i)
    for s in SHEETS:
        for m in re.findall(r"\b([A-Z]\d+)\b", s[2]):
            if m not in rows: bad.append("sheet '%s' cites %s, which does not exist" % (s[0], m))
        for b in s[4]:
            if not 1 <= b <= len(BT): bad.append("sheet '%s' cites BT-%02d, which does not exist" % (s[0], b))
    unc = [r for r, v in cov_r.items() if not v] + [a for a, v in cov_a.items() if not v]
    used = set(b for s in SHEETS for b in s[4]); orphan = [i for i in range(1, len(BT) + 1) if i not in used]
    print("build tests: %d; ledger rows covered %d of %d; allowances covered %d of %d; specification sheets %d; tests not on any sheet: %s" % (len(BT), sum(1 for v in cov_r.values() if v), len(cov_r), sum(1 for v in cov_a.values() if v), len(cov_a), len(SHEETS), orphan or "none"))
    if bad or unc or orphan:
        for b in bad: print("ERROR:", b)
        for u in unc: print("UNCOVERED:", u)
        sys.exit(1)
    if not write: return
    out = ["# Build tests for the proposed 17 nm machine", "", "GENERATED by `blueprint/build_tests.py`; edit the data there, not this file.", "",
           "Each test settles numbers this design assumes but cannot prove on paper. Report a result against its BT number: the",
           "ledger rows and budget rows it touches are listed with it. The order is by how early a test can be run and how much",
           "of the design it puts at risk. Level: what to test and the pass mark. No process recipes. Nothing here is ASML's.", ""]
    for i, (title, rs, al, art, meas, ok, fail) in enumerate(BT, 1):
        out += ["## BT-%02d  %s" % (i, title), "", "- **Settles:** ledger %s; budget rows: %s" % (", ".join(rs), "; ".join(a.replace(":", " - ") for a in al)), "- **Test article:** " + art, "- **Measure:** " + meas, "- **Pass:** " + ok, "- **If it fails:** " + fail, ""]
    out += ["## Coverage", "", "| Ledger row | Label | Build tests |", "|---|---|---|"] + ["| %s | %s | %s |" % (r, rows[r][4], ", ".join("BT-%02d" % b for b in v)) for r, v in cov_r.items()]
    out += ["", "| Budget allowance | Build tests |", "|---|---|"] + ["| %s | %s |" % (a.replace(":", " - "), ", ".join("BT-%02d" % b for b in v)) for a, v in cov_a.items()]
    open(HERE + '/BUILD_TESTS.md', 'w', encoding='utf-8').write("\n".join(out) + "\n")
    sh = ["<!-- SPEC SHEETS BEGIN (generated by blueprint/build_tests.py) -->", "## Specification sheets (rung 1)", "",
          "One sheet per subsystem: the design choice, the numbers already in the ledger, the acceptance test, and the build",
          "tests (`BUILD_TESTS.md`) that would confirm or kill them.", ""]
    for name, choice, nums, test, bts in SHEETS:
        sh += ["### " + name, "", "- **Design choice:** " + choice, "- **Numbers:** " + nums, "- **Acceptance test:** " + test, "- **Build tests:** " + ", ".join("BT-%02d" % b for b in bts), ""]
    sh += ["<!-- SPEC SHEETS END -->"]
    p = HERE + '/BLUEPRINT.md'; s = open(p, encoding='utf-8').read(); blk = "\n".join(sh)
    if "<!-- SPEC SHEETS BEGIN" in s: s = s[:s.index("<!-- SPEC SHEETS BEGIN")] + blk + s[s.index("<!-- SPEC SHEETS END -->") + len("<!-- SPEC SHEETS END -->"):]
    else: i = s.index("## Rung 2"); s = s[:i] + blk + "\n\n" + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
if __name__ == "__main__":
    main(write="--check" not in sys.argv)

#!/usr/bin/env python3
"""Chapter 2: the build tests and specification sheets of the proposed 17 nm machine, kept as data.

Writes BUILD_TESTS.md and the specification-sheet section of BLUEPRINT.md, and refuses to
write anything if an unverified ledger row or a budget allowance that the design rests on
has no build test. A build test is the feedback hook: an engineer's result is reported
against a BT number, which maps to the ledger rows and budget rows listed with it.
Level: what to test and the pass mark. No process recipes."""
import csv, sys, re
HERE = __file__.rsplit('/', 1)[0] if '/' in __file__ else '.'

# Ledger rows the 17 nm design rests on that nobody has verified. Since chain 4 run 5 the list is not kept by hand: every row that
# BLUEPRINT.md cites and the ledger labels OPEN-UNVERIFIED or REPORTED must be settled by a build test, unless it is exempted here with a reason.
EXEMPT = {"D5": "second rung (13 nm), not this machine", "D6": "third rung (8 nm), not this machine", "E12": "second rung (13 nm), not this machine", "E8": "superseded by the rigorous image calculation (E10, E13)",
          "H3": "a risk ranking, the drafter's judgment: nothing to measure", "L1": "a statement about what is public, not about the machine", "M4": "the maker's reported targets for another machine: the source of the scaling, not a claim about this one",
          "R1": "the maker's reported figures for another machine, used only to test the throughput model", "K3": "an estimate about the maker's 2019 machine, not this one", "B0": "a conjecture about the maker's budget, not this design",
          "C0": "the small-field machine of section 10, not this machine", "E18": "the drafter's reruns of the fifth referee's points", "E16": "the first overlay table, replaced row for row by E26, which the tests settle", "E27": "the drafter's reruns of the sixth referee's points", "G12": "a classing of the tests themselves against the measurements on file: settled by reading metrology sources, not by a build test",
          "U1": "the maker's published specification for another machine: a requirement's source, settled by reading", "U2": "the maker's published specification for another machine: a requirement's source, settled by reading",
          "U3": "the roadmap's statement of need: a requirement's source, settled by reading", "U4": "the use case: a requirement's source, settled by reading",
          "U5": "a proposed requirement: settled by the author's ruling, not by a build test",
          "E35": "a proposed budget of chain 6 run 4 (three new rows, the unlike-layer term, masks written for the machine); its build tests are written when the tables are reworked (run 7)",
          "G13": "a design position of chain 6 run 3 (one design point at the source's reserve); the tests are rewritten for it when the tables are reworked (run 7)",
          "H13": "a design position of chain 6 run 2 (three heater zones, heat removed 15 mm under the surface); BT-03 is rewritten for it when the tables are reworked (run 7)", "H14": "patents on mirror heating: background, nothing this machine is tested against",
          "M5": "Chapter 1's estimate of the machine's share of on-product overlay, used here only to bracket a proposed requirement", "J1": "a maker's report on another optics set", "K6": "the maker's own figures for its machine"}
def need_rows():
    rows = {r[0]: r for r in csv.reader(open(HERE + '/../claim_ledger.csv', encoding='utf-8', newline=''))}
    text = open(HERE + '/BLUEPRINT.md', encoding='utf-8').read(); i = text.find("<!-- SPEC SHEETS BEGIN"); j = text.find("<!-- SPEC SHEETS END -->")
    if i >= 0: text = text[:i] + text[j:]                         # the sheets are generated from this file; they are checked separately below
    cited = sorted(set(m for m in re.findall(r"\b([A-Z]\d+[a-z]?)\b", text + " ".join(sh[2] for sh in SHEETS)) if m in rows), key=lambda x: (x[0], int(re.sub(r"\D", "", x))))
    return [m for m in cited if rows[m][4] in ("OPEN-UNVERIFIED", "REPORTED") and m not in EXEMPT]
# every allowance in the budget tables of BLUEPRINT.md
NEED_ALLOW = ["light:illuminator mirrors 67%", "light:illuminator geometry 66%", "light:mask 65%", "light:projection mirrors 67%", "light:colour 0.80", "light:hydrogen 0.97", "light:scatter 0.95", "light:dose margin 0.90", "light:source 300 W",
  "throughput:exchange 4 s", "throughput:20 m/s2 and 26 ms",
  "wavefront:substrate figure 0.035", "wavefront:coating evenness 0.02", "wavefront:polarisation 0.024", "wavefront:alignment residual 0.05", "wavefront:drift 0.035", "wavefront:heat 0.035",
  "placement:fixed 0.59 per machine", "placement:bow by mirror movements", "heat:load steady per mirror", "heat:hot figure", "heat:fixed heater pattern for the reference masks", "heat:zero-expansion temperature to 1 K", "frame:sensor 4 pm", "frame:mounts 5.6 pm", "frame:calibration every lot", "wafer heating:removal matched 5%",
  "mirror:all six mirrors, tilt and sideways", "mirror:along the axis 0.3-4.0 nm", "mirror:radius 0.3-5.4 ppb", "image:roughness on each of six mirrors", "linewidth:dose set within 5%", "isolation:rows met on a VC-D floor", "light:outside the band at the wafer", "particles:none in 100 loads",
  "cross:scale between measurements 0.09", "cross:mirror heating shape 0.21", "cross:wafer table after the step 0.19", "cross:mirror drift 0.18", "cross:allowances shared with the scan direction",
  "focus:height 20", "focus:flatness 30", "focus:table 15", "focus:mask 1", "focus:mirror drift 10", "focus:heat 15", "focus:best focus 15",
  "overlay:wafer table 0.19", "overlay:mask table 0.19", "overlay:wafer heating 0.20", "overlay:mirror heating 0.11", "overlay:focus slide 0.03", "overlay:pole balance 0.054", "overlay:mirror drift 0.20", "overlay:wafer alignment 0.20", "overlay:mask height 0.19", "overlay:wafer clamp 0.20", "overlay:mask heating 0.20", "overlay:frame 0.10", "overlay:mask alignment 0.10", "overlay:independence", "light:reserve counted once as margin",
  "dose:pulse noise 1.5%", "dose:energy sensor 0.2%", "linewidth:uniformity 0.5%", "linewidth:flare 0.5%", "linewidth:blur 3 nm", "image:steepness 2.16 in focus, 2.0 over 140 nm", "image:flare 5%", "image:mid-scale roughness 0.098", "image:pole balance 2%", "image:jitter 0.2", "vacuum:particles without a membrane"]

BT = [  # title, settles (rows), allowances, test article, measure, pass, if it fails
 ("Illuminator geometric efficiency", ["G5", "G4", "H4", "G9", "G11"], ["light:illuminator geometry 66%", "light:reserve counted once as margin"],
  "First a ray-traced model of a facet illuminator filling a 26 x 1 mm arc with two poles (13% of the pupil) from a 0.2 mm, 5 sr source; then a bench mock-up at a convenient wavelength.",
  "Fraction of the light entering the illuminator that lands inside the arc and inside the poles, mirror reflectivity excluded.",
  "At least 66% (at least 43% if the coatings reach 70%).",
  "Wafer power and speed fall in proportion (1.0 W gives 113 wafers/hour). The 20% source reserve is this budget's only margin and is counted once (G9): a geometry of 55% spends all of it and still gives the 130 wafers/hour required; below that the requirement is missed."),
 ("Mirror figure and a test accurate enough to prove it", ["E14", "E22", "J3", "J4"], ["wavefront:substrate figure 0.035", "image:mid-scale roughness 0.098", "image:roughness on each of six mirrors"],
  "One off-axis aspheric mirror of the largest size in the prescription (cut from a 0.72 m parent), in the real substrate material.",
  "Surface figure by two independent interferometric methods, each with a stated absolute accuracy, reported as a map and as its spectrum. Two bands are meant. FIGURE is every ripple longer than 1/2.5 of the diameter of one field point's beam footprint on that mirror (footprint radii of 30 to 117 mm by mirror, so ripples longer than 24 to 94 mm), over all the area the strip uses, with piston, tilt and power removed. MID-SCALE is the shorter roughness that throws light out of the image but still onto the wafer: this dossier's flare figure counts ALL the light such roughness scatters, so the model sets no edges for the band, and the makers' reports on file (J3, J4) give their figures without band limits that have been read here; the band must be agreed with the maker before the number means one thing. Ripples between the two bands are in NEITHER model, so the whole spectrum is reported and that gap is visible.",
  "Figure of the bare substrate 0.035 nm RMS or better (0.04 nm for the finished, coated mirror: BT-23); the two methods agree to 0.02 nm. Mid-scale roughness 0.098 nm RMS or better (the figure at which six mirrors scatter 5.0%; at 0.10 nm it is 5.2% and the computed image is unchanged to the digits quoted) on this mirror and then on each of the six delivered mirrors, since the 5% of flare is the sum over all six (the makers' reports on file give 0.13 and 0.089). The figure's spectrum is part of the result: at the same 0.04 nm the fixed placement of 17 nm lines is expected to be 0.22 nm (3 sigma) per machine if the error is spread evenly over ripples down to a tenth of a footprint, and 0.54 to 0.67 nm if it sits in the broadest ripples (imaging/direct17.py).",
  "At 0.05 nm for the finished mirror the sharpness budget keeps 8% instead of 22%. At 0.06 nm the total is 0.32 nm and the 0.30 nm target is missed. Pattern position is a separate matter and is already not met at 0.04 nm (BT-06)."),
 ("Mirror heat: a steady load and a hot figure", ["H8", "H11", "H6", "H5"], ["wavefront:heat 0.035", "focus:heat 15", "heat:load steady per mirror", "heat:hot figure", "heat:fixed heater pattern for the reference masks", "heat:zero-expansion temperature to 1 K", "overlay:mirror heating 0.11", "mirror:radius 0.3-5.4 ppb"],
  "Stage A, on a bench: a substrate of the mirror glass 50 mm thick, cooled at the back, in vacuum, with one heater that lays down the two-spot pattern of the reference mask at the mirror's load and a second that fills in the same pattern when the first is switched off. Stage B, in the machine: the assembled optics with real light, their fill-in heaters, and the image sensor on the wafer table.",
  "Stage A: the surface by interferometry while the patterned load is stepped by a fifth and followed for an hour; the heat the substrate absorbs, from the heaters' meters and the coolant's heat balance; the glass's zero-expansion temperature, on witness pieces from the same blank and as the temperature at which the heated surface stops moving. Stage B: the sideways position of the image at the two ends of the arc, the position of 17 nm lines along the scan and best focus, when the machine switches between light and fill-in heaters at the same nominal absorbed power, and when the mask is changed for another of the reference family.",
  "Stage A: for a step of a fifth of the load the wavefront changes, at its largest over the hour, by no more than the model's figure per watt (first mirror 0.19 nm per watt, 0.15 nm for 0.8 W; second 0.24; third 0.13; fourth 0.02; fifth 0.20; last 0.07), and the heaters hold the absorbed power, for the six mirrors in order at the upper and lower loads, to 0.11-0.24, 0.05-0.16, 0.11-0.23, 0.53-0.56, 0.05-0.10 and 0.12-0.13 W (heat/mask17.py). The surface change for such a step is 0.08 nm on the first mirror, six times the 0.012 nm repeatability one maker reports; on the fourth and last mirrors it is 0.003 and 0.005 nm, below that repeatability, so there the whole load is switched (0.014 and 0.023 nm of surface) and the test bounds the response without measuring it. The zero-expansion temperature is within 1 K of the value the mirror was figured for, over all the used area. Stage B: switching between light and heaters moves the image at the arc's ends by no more than 0.43 nm across the scan, the figure the model gives when every mirror is at its allowance; moves 17 nm lines by no more than 0.11 nm along the scan (the overlay row; the model expects 0.06 to 0.09); and moves best focus by no more than 15 nm (the focus budget's heat row). Stage B is a test of the whole set and cannot say which mirror is off. The frozen-in shape is measured and compared with the model's 0.27 to 4.1 nm. Each mirror's radius of curvature must hold to 0.3 ppb on the tightest mirror and 5.4 on the loosest: at its tolerance the used patch tilts by about 10 pm from edge to edge and curves by 0.6 to 9 pm, which no surface map on file resolves, so this mark is tested only in the machine, as the position and scale of the image (BT-06, BT-26).",
  "Without heaters the model gives 0.34 to 5.1 nm of wavefront coming and going with the light, 10 to 146 times the allowance. With heaters of a fixed pattern, a mask outside the reference family is not covered: 34 nm lines leave 0.5 to 1.8 nm of wavefront error, a mask half as bright again 0.8 nm or more. The choices are then heaters whose pattern follows the mask, less absorbed power (lower throughput), or cooling nearer the surface."),
 ("Light budget, element by element", ["G5", "E1", "H4"], ["light:illuminator mirrors 67%", "light:mask 65%", "light:projection mirrors 67%", "light:colour 0.80", "light:scatter 0.95", "light:hydrogen 0.97"],
  "Coated witness samples for each mirror type at its angle of incidence; a mask blank; a gas cell.",
  "Reflectivity across the source's band with a calibrated reflectometer; scatter outside the image cone; transmission of 5 m of hydrogen at 5 Pa.",
  "Mirrors 67% each, mask clear area 65%, colour factor 0.80, scatter 0.95, gas 0.97: product without the illuminator's geometry at least 0.79%.",
  "Each point of shortfall is a point of wafer power. The source reserve is the budget's only margin and is counted once (G9): a shortfall here spends it too."),
 ("Source", ["G1", "G7", "E15", "G5"], ["light:source 300 W", "light:dose margin 0.90", "dose:pulse noise 1.5%"],
  "The source itself, at its maker's acceptance test.",
  "In-band power at the doorway over an 8-hour run; repetition rate; the energy of every pulse, so that sums over any run of pulses can be formed afterwards; plasma size.",
  "300 W in band for 8 hours (the budget uses 250 W of it); 50 kHz; the energy summed over any 200 consecutive pulses, weighted as the strip weights them, repeats to 0.33% at 3 sigma - a mark on the SUM, because a single-pulse figure (1.5%, 1 sigma, if pulses are independent) does not bound the dose when the noise is correlated; plasma no larger than 0.2 mm.",
  "Below 250 W usable, throughput falls in proportion. Pulse noise of 2% takes dose repeatability from 0.39% to 0.48% of an allowed 0.5%. Plasma size: 0.2 mm fits the poles 4.3 times over, but 0.4 mm only 1.06 times, so 0.2 mm is the specification and 0.4 mm is not a fallback."),
 ("As-built placement of the finest lines, and the bow that corrects part of it", ["E24", "E25", "E26", "E28", "E14"], ["placement:fixed 0.59 per machine", "placement:bow by mirror movements", "wavefront:alignment residual 0.05"],
  "The first assembled projection optics with its wavefront sensor and mirror adjusters, and test masks with 17 nm and 34 nm lines beside coarse marks.",
  "Wavefront in the machine at nine points along the strip, kind by kind. The printed position of the 17 nm lines along the strip, with the MACHINE AGAINST ITSELF as the reference: one mask is printed at its normal place, shifted along the strip by one and by two mark spacings with the wafer table shifted to match, and turned by half a turn, so that the same line on the mask is printed through different points of the strip and the mask's own placement errors (about 0.5 nm at the wafer, larger than the mark) fall out of the differences. The result compared with what blueprint/imaging/shift17.py predicts from the measured wavefront; then all of it again after the mirrors are moved to add a bow, with the wavefront measured again.",
  "Prediction and print agree to 0.1 nm at each of the nine points; for that the three-fold kinds of wavefront error, which move 17 nm lines 6.5 nm per nm, must be measured to 0.015 nm. ONE machine's own figure: after an offset, a rotation and a bow, the root-mean-square over the nine points of the 17 nm lines' placement along the scan is 0.28 nm or less. That is the 90th percentile of machines whose six mirrors each meet 0.04 nm exactly (median 0.17 to 0.18 nm, a tenth of them below 0.09 to 0.11; imaging/cross17.py): one conforming machine in ten is expected to fail this mark and must have a mirror reworked or be accepted on its measured figure. The population figure, 0.55 to 0.59 nm at three standard deviations (E25), describes many machines and is NOT a pass mark for one. 34 nm lines land within 0.08 nm of the 17 nm lines at every point. The mirror movements (up to about 2 micro-radians and 2 micrometres) change the measured wavefront by less than the sensor's 0.02 nm.",
  "This is the term that keeps two machines from matching: 0.20 nm (1 sigma) per machine is 0.59 nm at 3 sigma, and two machines are then expected at 1.16 to 1.22 nm against 1.18, a stated limit of this design. If the bow cannot be set, the figure is 0.27 nm per machine and two machines miss the target (1.4 nm). Nothing in this design corrects the rest: that needs masks written for one machine, mirrors about three times better, or a mirror whose shape can be adjusted in place."),
 ("In-machine wavefront sensor", ["G6", "E14"], ["wavefront:alignment residual 0.05"],
  "The image and wavefront sensor on the wafer table, with a reference optic.",
  "Repeatability of the measured wavefront over days, kind by kind, and against a deliberately introduced known change.",
  "Repeatable to 0.02 nm RMS, which is what it takes to show the 0.05 nm left after alignment in the machine (the wavefront table's alignment row): with the sensor at 0.02 nm, a measured residual of 0.046 nm or less shows the row is met.",
  "The sensor is the only way to know a machine's as-built pattern shift (BT-06). At 0.04 nm its error alone leaves the predicted pattern position uncertain by 0.07 nm (1 sigma)."),
 ("Mirror mounts and position sensors", ["G6", "G8", "E26"], ["cross:mirror drift 0.18", "overlay:mirror drift 0.20", "wavefront:drift 0.035", "focus:mirror drift 10", "frame:sensor 4 pm", "frame:calibration every lot", "mirror:all six mirrors, tilt and sideways", "mirror:along the axis 0.3-4.0 nm"],
  "First a dummy of the last mirror on its real mount, with six-axis sensors, on a piece of the sensor frame, in vacuum; then each of the six mirrors in the assembled optics.",
  "Position against the frame over one lot, 11.5 minutes, under the floor vibration and table reaction forces of the real machine; each sensor's drift over the same time on a NULL ARTICLE: sensor head and target both fixed to one block of zero-expansion glass held steady to 0.6 mK, so that any change it reads is its own.",
  "Held for one lot of 11.5 minutes, mirror by mirror (tilt in nrad / sideways in nm / along the axis in nm): first 0.10 / 0.36 / 1.3; second 0.07 / 0.11 / 4.0; third 0.15 / 0.10 / 1.3; fourth 0.08 / 0.09 / 0.36; fifth 0.16 / 0.08 / 0.28; last 0.04 / 0.02 / 0.44 (0.70 of D8's figures, since the overlay row is 0.20 nm). Each sensor steady to 4 pm at the mirror's edge over that time: on the null article it reads a change of no more than 4 pm in 11.5 minutes, which it must resolve to about 1.3 pm to show.",
  "The mirror-drift row grows; doubling it takes the margin on one machine from 21% to 8%. Calibrating every wafer instead of every lot loosens the drift part about 25 times, at a cost in throughput."),
 ("Sensor frame", ["G6", "G8"], ["overlay:frame 0.10", "frame:mounts 5.6 pm"],
  "The frame, or a full-length section of it, with its temperature control.",
  "Temperature along the frame between alignments; the expansion of the frame's material on witness pieces; movement of one mirror's sensor mounts against each other over one lot, read by a sensor of BT-08 bridged across them.",
  "Mean temperature within 10 mK between alignments and the material's expansion 20 ppb/K or less, which together give 0.10 nm over 0.5 m (the length change itself, 2 parts in ten thousand million, is inferred and not measured: no length reference that fine is on file); a mirror's sensor mounts steady against each other to 5.6 pm over one lot, which over 0.5 m at 20 ppb/K is a temperature difference steady to 0.6 mK, read to 0.2 mK.",
  "A shorter interval between calibrations, at a cost in throughput, or a frame material of lower expansion."),
 ("Wafer table", ["E26", "G3"], ["cross:wafer table after the step 0.19", "overlay:wafer table 0.19", "focus:table 15", "throughput:20 m/s2 and 26 ms", "image:jitter 0.2"],
  "The wafer stage with its real mass, motors and sensors, in six axes.",
  "Position error against the frame from the moment exposure starts, during scans at 0.25 m/s with 20 m/s2 reversals, read by the loop's own sensors and by a second set on the frame that the loop does not use.",
  "0.19 nm in plane, 0.2 nm of jitter and 15 nm vertically for every point that enters the strip 16 ms or more after the end of acceleration; moving mass known to the feedforward to 0.03%; resonances at 1 kHz or above, known to 1%.",
  "A longer settling time: each extra 10 ms per field costs about 5 wafers/hour."),
 ("Mask table and mask height", ["E26"], ["overlay:mask table 0.19", "overlay:mask height 0.19", "focus:mask 1"],
  "The mask stage at four times the wafer's speed, with a clamped mask.",
  "Position error at wafer scale; height of the patterned surface over the lit strip.",
  "0.19 nm at wafer scale (0.76 nm at the mask), on sensors the loop does not use; height of the patterned surface within 11 nm over the lit strip.",
  "At 16 nm, the earlier allowance, the margin on one machine falls from 21% to 17%."),
 ("Wafer heating and the cooling plates", ["E5", "E15", "H6", "E26"], ["overlay:wafer heating 0.20", "wafer heating:removal matched 5%"],
  "A wafer on the real table under a heat load equal to 20 mJ/cm2 at 0.25 m/s, with two cooled plates 2.5 mm long beside the strip.",
  "The position of marks printed at the full heat load against a reference layer printed on the same wafer and machine through a nearly dark mask, which heats the wafer by a few percent as much; before and after the per-field correction. The heat the plates remove, from their coolant's heat balance.",
  "0.20 nm (3 sigma) left after correction between the hot layer and the reference layer; the heat the plates remove equal to the heat the dose puts in within 5%, which at about 1.3 W is 0.07 W. With 400 Pa in a 0.1 mm gap the plates sit 11 to 22 K below the wafer, depending on how fully the gas takes up each wall's temperature (heat/plates17.py), read by thermometers in the plates; the gas raises the pressure around the optics by no more than 0.5 Pa (a mark proposed here, not computed: a tenth of the 5 Pa of hydrogen, which would cost 0.3% of the light).",
  "Without plates the simulation leaves 0.92 nm in one exposure against the 0.20 nm this row allows; two layers on one machine would then differ by 1.30 nm from this row alone, more than the whole 1.05 nm target: the machine then needs a lower dose rate or a better model."),
 ("Mask heating and its correction", ["H6", "H5", "E26"], ["overlay:mask heating 0.20"],
  "A mask blank on its clamp under 5 to 20 W of absorbed heat on the pattern area.",
  "Front and back temperature on a dummy mask carrying thermometers; marks at the field edge printed on one wafer through the optics with the mask cold and with it hot, before and after a correction computed from temperature.",
  "Front no more than 7 K above the back, read to 0.5 K; 0.20 nm (3 sigma) left at the wafer after correction. At the mask that is 0.8 nm, below the mask-placement measurement on file (about 2 nm at the mask), which is why it is read through the optics on a wafer.",
  "A lower-expansion mask substrate, or a membrane-free mask kept cooler by gas, or a larger row."),
 ("Wafer clamp", ["E26", "E9"], ["overlay:wafer clamp 0.20", "focus:flatness 30"],
  "The wafer table's clamp with real wafers, loaded repeatedly.",
  "Clamped wafer shape; the printed position of marks when the same wafer is unloaded, loaded and printed again, 20 times.",
  "Burl heights matched to 2.6 nm over 5 mm or repeatable to that; flatness within the 26 x 1 mm strip 30 nm; over 20 loads the wafer's marks land within 0.20 nm (3 sigma) of themselves after alignment.",
  "Flatness of 45 nm takes focus from 46 to 57 nm, still inside 70 but with 19% to spare instead of 35%."),
 ("Alignment on real marks", ["E26", "G6"], ["overlay:wafer alignment 0.20", "overlay:mask alignment 0.10"],
  "The alignment sensor on wafers that have been through film deposition and polishing; the mask alignment sensor.",
  "Mark position on one wafer loaded 20 times; the difference between two mark designs side by side on the same wafer, before and after film deposition and polishing; and, if one can be found, an independent measurement of where the marks truly are.",
  "Repeats to 0.20 nm (3 sigma) per wafer; the two mark designs agree to 0.20 nm after processing; 0.4 nm at the mask, as repeatability through the optics. These bound the row from below. ACCURACY on processed marks needs an independent position reference good to 0.07 nm, and none is on file.",
  "More marks per wafer, at a cost in time per wafer."),
 ("Height sensing and best focus", ["E14", "G6"], ["focus:height 20", "focus:best focus 15"],
  "The level sensor on product-like wafers; the image sensor.",
  "Measured height against an independent height map; repeatability of the best-focus setting.",
  "Height within 20 nm (3 sigma) of the independent map on product-like wafers; the best-focus setting repeats to 15 nm (3 sigma).",
  "The focus budget has 35% to spare with every allowance on; either can double and the total stays inside 70 nm."),
 ("Dose control, evenness, flare and the poles", ["E15", "E22", "G10"], ["dose:energy sensor 0.2%", "linewidth:uniformity 0.5%", "linewidth:flare 0.5%", "image:flare 5%", "image:pole balance 2%", "overlay:pole balance 0.054", "linewidth:dose set within 5%"],
  "The illuminator and projection optics with an energy sensor, a dose sensor at the wafer and a pupil-imaging sensor; a test mask carrying a dark square 2 micrometres wide in a clear field, repeated along the strip.",
  "Dose repeatability point to point; dose along the 26 mm strip; flare as the light reaching the centre of the dark square, as a share of the clear-field dose, at the middle and both ends of the strip; the integrated brightness of each pole at the pupil; the mean dose against the dose that prints 17 nm lines to size.",
  "Dose repeats to 0.5% (3 sigma); dose even along the strip to 0.5%; flare at the dark square 5% or less everywhere and the same along the strip to 0.5% of the clear-field dose; the two poles equal to 2%; mean dose within 5% of the dose to size.",
  "The line-width budget uses 43% of its allowance, so dose and evenness can roughly double. Flare is different: at 8.5% the focus range falls from 140 to 90 nm and the focus budget no longer closes."),
 ("The image itself", ["E15", "E14", "E22"], ["image:steepness 2.16 in focus, 2.0 over 140 nm", "linewidth:blur 3 nm"],
  "The assembled optics, a test mask with 17 nm lines and spaces, and a resist.",
  "Line width of printed 17 nm lines over a grid of doses and focus settings, at five heights along the strip; the resist's blur from the same data.",
  "At every focus setting within 70 nm either side of best focus, the line width changes by no more than 0.17 nm for each percent of dose (that is a steepness of 2.0); at best focus by no more than 0.16 nm (steepness 2.16); resist blur 3 nm or less.",
  "A blur of 4 nm leaves a steepness of 1.92 at best focus and nowhere 2.0 (margin17.py at the design's 5% flare): the design then needs a different resist or accepts a threshold below 2."),
 ("Focus sliding other line widths", ["E26"], ["overlay:focus slide 0.03"],
  "Test masks with 17 to 34 nm lines, printed at set focus offsets.",
  "Pattern position against focus for each line width.",
  "For 34 nm lines no more than 5.1 thousandths of a nm per nm, read over 100 nm either side of best focus, where it comes to 0.5 nm each way (0.23 nm at 46 nm of focus error, stated outside the 17 nm lines' budget). For 17 nm lines the row asks no more than 0.6 thousandths (0.03 nm at 46 nm): over the 70 nm either side in which they print that is 0.04 nm in all, which nothing on file resolves, so the row is taken on the model once the 34 nm figure and the poles' balance (BT-17, 2%) agree with the model to a tenth.",
  "Poles chosen for the layer's mix of line widths instead of one width, at some cost in steepness."),
 ("Throughput", ["G5", "G7", "G9", "G11"], ["throughput:exchange 4 s", "throughput:20 m/s2 and 26 ms"],
  "The two tables and the wafer handler.",
  "Time per field and time to exchange wafers over a full lot.",
  "246 ms per field at 20 mJ/cm2 (a scan of 36.96 mm at 0.25 m/s, a 72 ms sideways step, 26 ms of ramp and settling) and 4 s per exchange: 130 wafers/hour at 1.30 W, against the author's requirement of 130.",
  "Each extra second of exchange costs about 5 wafers/hour."),
 ("Overlay as a whole, and whether the rows are independent", ["E26", "E29"], ["overlay:independence", "cross:allowances shared with the scan direction"],
  "One machine against itself over days, with reference wafers carrying 17 nm lines and coarse marks. A second machine only to report the two-machine figure, which is a stated limit of this design and not a pass mark.",
  "Overlay of a second layer on a first, along and across the scan, over at least 20 wafers: 17 nm lines over 17 nm lines, and 17 nm lines over a coarse feature. Then the same with the second layer given half the dose, so that the heat in wafer, mask and mirrors differs between the layers, and the overlay averaged over the wafers to leave the part that repeats.",
  "Mean plus three standard deviations, 17 nm lines over 17 nm lines on one machine: 1.05 nm or less along the scan and across it (the budget predicts 0.83 and 0.74). Independence of the heat rows: with half the dose in the second layer the repeating part of the overlay is no larger than 0.15 nm anywhere in the field along the scan (half of the three heat rows in quadrature); 0.26 nm, half their plain sum, means they act together.",
  "If the heat rows act together the one-machine figure is 1.01 nm along the scan and 1.00 nm across it; with the frame and focus rows in step as well, 1.054 and 1.037 against a target of 1.046, a hair over it along the scan. The largest correlated pair must then be found and removed by design. 17 nm lines over a coarse feature are expected at 0.97 to 1.01 nm, inside the target without the margin."),
 ("Vacuum, hydrogen and particles on a mask with no membrane", ["G3", "G10"], ["vacuum:particles without a membrane", "particles:none in 100 loads"],
  "The mask compartment and mask handling path.",
  "Particles of 50 nm and larger added to a mask's pattern area, counted by inspecting the mask before and after.",
  "None added in 100 consecutive mask loads and 100 hours of exposure. That level is this dossier's proposal; a mask owner may set a stricter one.",
  "A protective membrane, which costs 19% of the light (H1). That needs 23% more source and does not fit inside the source reserve of 20%, which is the light budget's only margin (G9): throughput falls to 116 wafers/hour."),
 ("Coatings as a source of figure error", ["J8", "G5"], ["wavefront:coating evenness 0.02", "wavefront:polarisation 0.024"],
  "Coated witness mirrors, and one full-size substrate of the fifth mirror's shape carrying its graded coating.",
  "Figure before and after coating (the difference is the coating's); reflectivity and reflected phase for both polarisations across the mirror, at the angles at which it is used.",
  "Added figure 0.02 nm RMS or better once tilt and focus are removed, which asks for layer thickness within 1 part in 12,000 of the intended profile. The mark equals the reproducibility of the best figure test on file (20 pm, J3), so one map before and one after cannot show it: nine maps before and nine after, the mirror remounted each time, bring the difference to about 0.009 nm IF the errors between mountings are random, which is not shown. Over the six mirrors the two polarisations' wavefronts differ by no more than 0.05 nm RMS: computed from the measured layer thicknesses and reflectivities, because no direct measurement of reflected phase at this level is on file.",
  "At 0.04 nm of added figure per coating the finished mirror is 0.053 nm and the sharpness budget keeps 4% (BT-02)."),
 ("Vibration: the rows met on a shaken floor", ["G10", "G6", "E7"], ["isolation:rows met on a VC-D floor"],
  "The assembled frame, tables and at least the last mirror on their isolators, on a floor that can be shaken.",
  "Table error and mirror position against the frame, with both tables scanning at full acceleration, while the floor is driven to 6.25 micrometres per second in each third-octave band from 1 to 80 Hz; the frame's own motion as a spectrum.",
  "The table rows (0.19 nm each, 0.2 nm of jitter) and the last mirror's tolerances of BT-08 are met under that floor. The floor level is ASSUMED: the real site's spectrum must be measured and the test repeated at it.",
  "Stiffer or softer isolation, or a quieter site; the table and mirror rows grow until then. No isolation design exists in this blueprint: only this requirement."),
 ("Light outside the band", ["G10", "E1"], ["light:outside the band at the wafer"],
  "The source and the full train of mirrors, or coated witness mirrors in the same number, with detectors for ultraviolet and infrared at the wafer plane.",
  "Power at the wafer plane outside the 13.5 nm band: ultraviolet weighted by the resist's response, and infrared from the drive laser.",
  "Resist-active ultraviolet no more than 0.5% of the in-band dose; infrared no more than 5% of the in-band power.",
  "A spectral filter, which costs in-band light and has no room in the light budget; or the flare and wafer-heating rows grow."), ("Placement across the scan, and its scale", ["E29", "E28", "H11"], ["cross:scale between measurements 0.09", "cross:mirror heating shape 0.21"],
  "The assembled optics with their heaters, the wafer table, and an image sensor on the table that reads the position of a coarse mark through the optics at the two ends and the middle of the arc.",
  "The sideways position of the image at the three points, wafer after wafer, while the heat absorbed by each mirror is stepped by its allowance and while lots start and stop; the table's own sideways error after its 26 mm step.",
  "Between two measurements one wafer apart (28 s) the scale across the scan changes the position at the arc's ends by no more than 0.09 nm, sensor included. With offset and scale removed, a step of each mirror's heat by its allowance moves a coarse feature by no more than 0.21 nm at the arc's ends. The image sensor must repeat to 0.05 nm to show this; whether such a sensor exists is not established here.",
  "Measured once a lot instead of at every wafer, the heat-driven change of scale is 0.37 to 0.44 nm at the arc's ends and two layers on one machine then differ by 0.96 nm across the scan, with 8% to spare and not 20. The shape row may grow from 0.21 to 0.34 nm before the 20% is lost."),
]
# Chain 5 run 4 (sixth referee pass, finding 9): what each test needs to be RUN - the instrument and the reference, the resolution it needs, and
# whether a figure for such an instrument is on file in this dossier. States: "FILE" a figure in the ledger resolves the mark; "ORDINARY" an
# instrument class in routine use, by the drafter's judgement, with no figure on file; "WALL" nothing on file resolves the mark (key into WALLS).
WALLS = {
 "figure": "An ABSOLUTE test of mirror figure near 0.012 nm on a full-size aspheric mirror. On file: 12 to 20 pm of repeatability and reproducibility, reported by two makers (J3, J4), which say nothing of an error common to every measurement; and 0.038 nm absolute for a whole optic's wavefront inside a small aperture (J2).",
 "hot": "A surface test repeatable to 0.012 nm on a mirror carrying its heat load in vacuum, and the zero-expansion temperature of a mirror blank known to 1 K over the used area. On file: the 12 pm repeatability is for an unheated mirror (J3); nothing on the temperature.",
 "wavefront": "A wavefront sensor in the machine repeatable to 0.02 nm RMS at an aperture of 0.25, with the three-fold kinds of error to 0.015 nm. On file: 0.038 nm absolute inside an aperture of 0.082, on a synchrotron (J2); nothing on repeatability.",
 "print": "The position of printed 17 nm lines and marks on a wafer read to 0.05 to 0.1 nm after averaging: an overlay reading several times finer than the 0.2 nm rows it has to prove. On file: nothing; the only placement measurement on file is mask registration, about 0.5 nm at the wafer.",
 "marks": "An independent reference for the true position of alignment marks on processed wafers, good to 0.07 nm. On file: nothing. Repeatability and the agreement of two mark designs can be tested; accuracy cannot.",
 "picometre": "Displacement sensing steady to 4 pm over 11.5 minutes in vacuum and resolving about 1.3 pm, proved on a null article. On file: nothing.",
 "image": "A sensor on the wafer table that reads the image's sideways position through the optics to 0.05 nm inside a wafer exchange, and the position of fine lines to 0.04 nm. On file: nothing.",
}
INSTR = {
 1: ("ORDINARY", "Stage one is a calculation. Stage two is the ratio of two readings of one detector, moved from before the illuminator to the arc; to tell 66% from the 55% floor the ratio must be good to 3 points in 66."),
 2: ("WALL", "figure", "Needs an interferometric test with an ABSOLUTE accuracy near 0.012 nm, a third of the mark, on a full-size off-axis aspheric mirror. One maker reports its figure test repeatable to 12 pm and reproducible to 20 pm (J3), another reproducible to 16 pm (J4): both are makers' reports of repeatability. Two independent methods agreeing to 0.02 nm is the check of absolute accuracy asked for here; no such comparison is on file. For the mid-scale roughness, makers report readings of 0.13 and 0.089 nm (J3, J4), so an instrument that reads this level is reported to exist."),
 3: ("WALL", "hot", "Stage A needs a surface test repeatable to about 0.012 nm while the mirror is heated in vacuum; one maker reports that repeatability for an unheated mirror (J3). ABSORBED power to 1.9% needs the coolant's heat balance good to 0.05 W: ordinary calorimetry in principle, no figure on file. No accuracy for the zero-expansion temperature of a blank is on file. Stage B needs the image sensor of BT-26."),
 4: ("ORDINARY", "A calibrated reflectometer at 13.5 nm. For ten reflections to be known to 5% together, each must be known to 0.5% of its value, 0.3 points in 67. Standards laboratories and synchrotron beamlines measure such reflectivity; their stated accuracy has not been read into this dossier, so whether 0.3 points is reached is not shown. Scatter and gas transmission are ratios of two readings."),
 5: ("ORDINARY", "The source maker's own acceptance instruments: an in-band power meter absolute to 5% (the reserve is 20%), a pulse-energy monitor whose own error on a sum of 200 pulses is below 0.1%, and a pinhole camera for the plasma. No accuracy figure for any of them is on file."),
 6: ("WALL", "print", "Needs the printed position of 17 nm lines read to about 0.05 nm at each point after averaging. The reference is the machine against itself, because mask registration (about 0.5 nm at the wafer) is coarser than the mark. The comparison with prediction also needs the wavefront sensor of BT-07."),
 7: ("WALL", "wavefront", "The article is the instrument. It must repeat to 0.02 nm RMS over days at an aperture of 0.25 and, for BT-06, read the three-fold kinds of error to 0.015 nm. The known change is made by moving one mirror a measured distance, which the mirror sensitivities (D8) turn into a known wavefront. On file is an absolute accuracy of 0.038 nm inside an aperture of 0.082 (J2), nothing on repeatability and nothing at this aperture."),
 8: ("WALL", "picometre", "Needs displacement sensing steady to 4 pm over 11.5 minutes in vacuum, resolving about a third of that. The reference is a null article, because no independent instrument finer than the sensor under test is on file."),
 9: ("WALL", "picometre", "Thermometers reading 1 mK of mean temperature and 0.2 mK of difference, and a dilatometer giving the material's expansion to about 5 ppb/K: ordinary in class by the drafter's judgement, no figure on file. The mounts' 5.6 pm needs the picometre sensing of BT-08."),
 10: ("ORDINARY", "Needs a position reading outside the control loop good to 0.06 nm at 20 kHz (G6): the loop's own error signal cannot show an error its sensors share. Mass to 0.03% is identified from the loop's force and acceleration; resonances from a measured frequency response. No out-of-loop figure for a table is on file."),
 11: ("ORDINARY", "As BT-10 for the table. The height of the patterned surface to 11 nm needs a height sensor at the mask good to about 4 nm; this blueprint specifies none and no figure is on file."),
 12: ("WALL", "print", "Needs the overlay between two layers of marks on one wafer read to 0.07 nm after averaging, and a heat balance on the plates good to 0.07 W. Neither is on file."),
 13: ("WALL", "print", "Thermometers on a dummy mask to 0.5 K (ordinary). The 0.20 nm at the wafer needs the same 0.07 nm overlay reading as BT-12; the placement measurement on file for masks is four times too coarse."),
 14: ("WALL", "print", "Clamped shape by an interferometer or height gauge reading 1 nm over 5 mm and 10 nm over the strip (ordinary in class, no figure on file). The in-plane mark needs the 0.07 nm overlay reading."),
 15: ("WALL", "marks", "Repeatability and the agreement of two mark designs need no outside instrument. Accuracy does, to 0.07 nm, and none is on file."),
 16: ("ORDINARY", "An independent height map good to about 7 nm on wafers carrying product films (a scanning-probe profile is the drafter's suggestion; no figure on file). Best focus is tested as repeatability only."),
 17: ("ORDINARY", "The machine's own sensors, used as ratios: a dose sensor at the wafer repeating to 0.2% (its allowance), a pupil sensor comparing the two poles to better than 1%, and the dark-square method for flare read over a ladder of doses to 0.5 points. No figure for any of them is on file."),
 18: ("ORDINARY", "Mean line width over a target read to about 0.03 nm, enough to tell a steepness of 2.0 from 1.92 over a dose ladder of 5% either way (an electron microscope averaging many lines is the drafter's suggestion; no figure on file). The 3 nm of resist blur is not read directly: it is fitted to the same data with the image model of imaging/margin17.py and is only as good as that model."),
 19: ("WALL", "print", "For 34 nm lines, position against coarse marks read to 0.1 nm over a focus ladder. For 17 nm lines the whole effect is 0.04 nm, below anything on file: taken on the model."),
 20: ("ORDINARY", "A clock: field times to 1 ms and exchange times to 0.1 s from the machine's own logs."),
 21: ("WALL", "print", "Needs the overlay of 17 nm lines over 17 nm lines read on the wafer to about 0.1 nm at three standard deviations and, for the half-dose test, a repeating error below 0.05 nm after averaging 20 wafers. The reference is the machine against itself. No overlay instrument figure is on file."),
 22: ("ORDINARY", "Inspection that finds a 50 nm particle on a patterned mask, before and after. No sensitivity figure is on file."),
 23: ("WALL", "figure", "The same figure test as BT-02, used as a difference of maps. Reflected phase for the two polarisations is computed from measured thickness and reflectivity, not measured."),
 24: ("WALL", "picometre", "The sensors of BT-08 and BT-10 while the floor is driven, with accelerometers on floor and frame (ordinary). It inherits BT-08's wall for the mirror."),
 25: ("ORDINARY", "Filtered detectors at the wafer plane for ultraviolet and infrared, calibrated to a tenth of their reading, and the resist's response against wavelength, which is the resist maker's and is not on file."),
 26: ("WALL", "image", "The article is the instrument: an image sensor on the wafer table that repeats to 0.05 nm across the scan inside a wafer exchange. Whether such a sensor exists is not established here."),
}
SHEETS = [  # subsystem, design choice, numbers (with ledger ids), acceptance test, BT numbers
 ("Source", "Tin laser-produced plasma, light collected over 5 sr to a doorway.", "300 W in band at the doorway available, 250 W used (G1, G7); 50 kHz; pulse noise 1.5%, 1 sigma (E15); plasma no larger than 0.2 mm (G5); a tenth held back for dose control (G5); light outside the band at the wafer: ultraviolet 0.5% of the dose, infrared 5% of the in-band power (G10).", "Maker's acceptance run of 8 hours at 300 W with every pulse's energy recorded; out-of-band power measured at the wafer plane.", [5, 25]),
 ("Illuminator", "Field-facet mirror with tiltable facets, pupil-facet mirror, two transfer mirrors; two poles matched to the pattern.", "Fills a 26 x 1 mm arc at the wafer; poles 13% of the pupil; geometric efficiency 66% or more (G5); mirrors 67% (G5); evenness along the strip 0.5% (E15); the two poles equal to 2% (E22).", "Efficiency, evenness and pupil shape measured at the mask plane.", [1, 4, 17]),
 ("Mask and mask table", "Reflective mask lit at 3.86 degrees, no membrane; table at four times wafer speed; mask cooled through its back.", "Clear-area reflectivity 65% (G5); pattern height within 11 nm (E26); table error 0.19 nm at wafer scale (E19, E26); substrate 5 ppb/K, front no more than 7 K above back, 0.20 nm after correction (H6); alignment 0.4 nm at the mask (G6).", "Table error and mask height measured under scan; heated-mask pattern movement before and after correction.", [4, 11, 13, 15, 22]),
 ("Projection optics", "Six mirrors, ring field, NA 0.25, fourfold reduction: the prescription in optics/hudyma_reopt_na025_ring1mm.json.", "Design residual 0.04-0.10 nm over a 1 mm strip (D7); six finished mirrors at 0.04 nm figure over all the area the strip uses, piston, tilt and power removed, of which the substrate 0.035 and the coating 0.02 (E14, J8, E25); coatings graded for each mirror's angles, 13 nm thicker at one edge of the fifth mirror (J7); total wavefront 0.23 of an allowed 0.30 nm (E14); flare 5%, which asks for mid-scale roughness of 0.098 nm (E22); reflectivity 67% each (G5). Placement of 17 nm lines as built: 0.18-0.20 nm (1 sigma) along the strip after an offset, a rotation and a bow set by mirror movements, as a figure for many machines; one machine in ten is expected to read above 0.28 nm (E27); it depends on the ripple spectrum of the figure error; nothing corrects the rest (E25).", "Wavefront of the assembled optics at wavelength at nine points along the strip, kind by kind: 0.30 nm RMS or better.", [2, 4, 6, 18, 23]),
 ("Mirror mounts, sensors and heat", "Each mirror held and measured against the sensor frame in six axes; heaters keep the heat on each mirror constant and even.", "Per mirror between calibrations: sideways 0.02-0.36 nm, tilt 0.04-0.16 nrad, along the axis 0.3-4.0 nm (0.70 of D8, for an overlay row of 0.20 nm; E26); each position sensor steady to 4 pm at the mirror's edge over one lot, 11.5 minutes, after which the image position is re-measured (G8); wavefront drift 0.035 nm (E14); heat 0.035 nm for all six mirrors together, shared by absorbed power; fill-in heaters with a fixed two-spot pattern hold each mirror's absorbed power steady to 0.05-0.56 W (0.05-0.24 W on the first two mirrors), and each mirror is figured for its hot state with the reference mask (H7, H10, H11).", "Mirror dummy held to its tolerance for one lot under real disturbances; heated-substrate shape change with the heaters working.", [3, 7, 8]),
 ("Wafer table", "Coarse and fine stage, six axes, measured against the frame; two tables so that one is measured while the other is exposed.", "0.25 m/s at 20 mJ/cm2, 20 m/s2, 10 ms allowed for jerk and 16 ms for settling (G5); 0.19 nm in plane from 16 ms after the end of acceleration, with the moving mass known to 0.03% (E19; simulated: 0.18); 15 nm vertically (E14); 300 Hz loop at 20 kHz, resonances at 1 kHz or above known to 1% (E4).", "Error against the frame during a full wafer of scans.", [10, 20]),
 ("Wafer clamp and cooling plates", "Burl clamp; two cooled plates either side of the lit strip with gas in the gap.", "Burl heights to 2.6 nm over 5 mm (E26); flatness in the strip 30 nm (E14); plates 2.5 mm long, 11 to 22 K below the wafer with 400 Pa in a 0.1 mm gap, heat removal matched to the dose within 5% (H9, E3); 0.20 nm left after per-field correction (E20, E26).", "Mark movement on a heated wafer before and after correction; clamped-wafer shape.", [12, 14]),
 ("Sensor frame and measurement", "One low-expansion frame carrying the optics' reference and every sensor.", "0.5 m at 20 ppb/K: mean temperature to 10 mK, 0.10 nm (G6, E26); temperature differences steady to 0.6 mK and each mirror's sensor mounts to 5.6 pm over one lot (G8); mirror sensors 4 pm (G8); tables to 0.06 nm at 20 kHz (G6); alignment 0.20 nm (E26); level sensor 20 nm, best focus 15 nm (E14); wavefront sensor repeatable to 0.02 nm (E14, G6).", "Each sensor on a null article, since no finer reference is on file; frame temperature and the expansion of its material; the table and mirror rows met on a floor shaken to the assumed level (G10).", [7, 9, 15, 16, 24]),
 ("Vacuum and cleanliness", "Hydrogen at about 5 Pa around the optics; a mask without a membrane.", "Hydrogen transmits 97% over 5 m (H1, G5); a 50 nm particle on the mask prints (H1). Contamination rate and optics lifetime are NOT specified here: no number for them exists in this dossier.", "Gas transmission; particles added per mask load.", [4, 22]),
 ("Dose, image and overlay as a system", "Dose set by pulse count through a graded strip; image and overlay verified on wafers.", "200 pulses per point; dose 0.39% of an allowed 0.5% (E15); line width 0.15 of 0.34 nm (E15); with every allowance on, steepness 2.16 in focus and above 2.0 over 140 nm of focus (5th percentile; E21, E22), provided the resist's blur is 3 nm or less; focus errors 46 nm (E14); overlay between two layers on ONE machine (E26, E29): 0.83 of 1.05 nm expected along the scan for 17 nm lines over 17 nm lines with independent rows, 0.74 of 1.05 nm across it with the scale measured at every wafer; two machines are a stated limit, 1.16-1.22 nm expected against 1.18 (E27); 130 wafers/hour against the author's requirement of 130, with the source's reserve as the only margin (G5, G11).", "Printed 17 nm lines through focus and dose; overlay of the machine against itself on reference wafers, along and across the scan.", [17, 18, 19, 21, 26]),
]
def main(write=True):
    rows = {r[0]: r for r in csv.reader(open(HERE + '/../claim_ledger.csv', encoding='utf-8', newline=''))}
    NEED_ROWS = need_rows(); cov_r = {r: [] for r in NEED_ROWS}; cov_a = {a: [] for a in NEED_ALLOW}; bad = []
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
    for i in range(1, len(BT) + 1):
        if i not in INSTR: bad.append("BT-%02d states no instrument" % i)
        elif INSTR[i][0] == "WALL" and INSTR[i][1] not in WALLS: bad.append("BT-%02d names a wall that is not listed" % i)
        elif INSTR[i][0] not in ("FILE", "ORDINARY", "WALL"): bad.append("BT-%02d has an unknown instrument state" % i)
    walls = {k: [i for i in sorted(INSTR) if INSTR[i][0] == "WALL" and INSTR[i][1] == k] for k in WALLS}
    for k, v in walls.items():
        if not v: bad.append("wall '%s' is hit by no test" % k)
    nwall = sum(len(v) for v in walls.values())
    for i, t in enumerate(BT, 1):
        if not re.search(r"\d", t[5]): bad.append("BT-%02d has a pass mark with no number in it" % i)
    unc = [r for r, v in cov_r.items() if not v] + [a for a, v in cov_a.items() if not v]
    used = set(b for s in SHEETS for b in s[4]); orphan = [i for i in range(1, len(BT) + 1) if i not in used]
    print("instruments: %d tests state one; %d need a measurement nothing on file can make (%d walls); %d rest on ordinary instruments with no figure on file" % (len(INSTR), nwall, len(WALLS), sum(1 for v in INSTR.values() if v[0] == "ORDINARY")))
    print("build tests: %d; ledger rows covered %d of %d; allowances covered %d of %d; specification sheets %d; tests not on any sheet: %s" % (len(BT), sum(1 for v in cov_r.values() if v), len(cov_r), sum(1 for v in cov_a.values() if v), len(cov_a), len(SHEETS), orphan or "none"))
    if bad or unc or orphan:
        for b in bad: print("ERROR:", b)
        for u in unc: print("UNCOVERED:", u)
        sys.exit(1)
    if not write: return
    out = ["# Build tests for the 17 nm candidate", "", "GENERATED by `blueprint/build_tests.py`; edit the data there, not this file.", "",
           "Each test settles numbers this design assumes but cannot prove on paper. Report a result against its BT number: the",
           "ledger rows and budget rows it touches are listed with it. The order is by how early a test can be run and how much",
           "of the design it puts at risk. Level: what to test and the pass mark. No process recipes. Nothing here is ASML's.", "",
           "**Sixth referee pass, 2026-12-09, finding 9, and what was done about it (chain 5, run 4).** The referee found that several tests",
           "could not be run or could not fail as written. Since then every pass mark is a number (the generator refuses one that is not), every",
           "test states the instrument and the reference it needs, BT-06 is restated for ONE machine with the machine as its own reference,",
           "BT-03, BT-12 to BT-16, BT-19 and BT-23 are restated so they can be run, and a test for placement across the scan exists (BT-26).",
           "What that work showed is the larger result: **%d of the %d tests need a measurement that nothing on file in this dossier can make.**" % (nwall, len(BT)),
           "They are listed under 'Metrology walls' at the end. A wall does not make a test wrong. It means the test cannot be run until someone",
           "shows the instrument, and until then the allowance it guards is unproven. Some of these may be reading debt, not physics: overlay",
           "tools and picometre interferometers are sold, by the drafter's recollection, and their figures have NOT been read into this dossier.",
           "The other %d rest on instruments of an ordinary class, by the drafter's judgement, with no figure on file either." % (len(BT) - nwall), "",
           "**Seventh referee pass, 2026-12-09: this list is v1.2 AS REFEREED.** The referee found that no test at all has an instrument on file, that",
           "three tests classed ordinary are plainly not (BT-10, BT-11, BT-18: 18 of 26 at a wall on its count), and that several marks cannot fail or",
           "cannot discriminate: BT-21's half-dose mark is wrong because the heaters hold mirror heat constant; BT-03's 0.43 nm fails a conforming machine",
           "at the lower loads (0.50) and its fourth-mirror mark exceeds that mirror's load; BT-06 fails one conforming machine in ten with no stated power",
           "against a bad one; BT-17's dark square does not measure all scattered light; BT-22 bounds the rate only below 3% per load; BT-20 has no time",
           "for the per-wafer scale measurement. Three stale figures were corrected as plain errors of text (BT-06 and BT-21); the rest is NOT reworked.", ""]
    for i, (title, rs, al, art, meas, ok, fail) in enumerate(BT, 1):
        out += ["## BT-%02d  %s" % (i, title), "", "- **Settles:** ledger %s; budget rows: %s" % (", ".join(rs), "; ".join(a.replace(":", " - ") for a in al)), "- **Test article:** " + art, "- **Measure:** " + meas, "- **Pass:** " + ok, "- **Instrument and reference:** " + ("NOTHING ON FILE RESOLVES THIS (wall: %s). " % INSTR[i][1] + INSTR[i][2] if INSTR[i][0] == "WALL" else "Ordinary class, no figure on file. " + INSTR[i][1]), "- **If it fails:** " + fail, ""]
    wl = ["## Metrology walls: marks that nothing on file can resolve", "",
          "Each line is a measurement a build test needs and no source in this dossier shows. A figure 'on file' is one in `claim_ledger.csv`.",
          "%d of the %d build tests stop at one of these %d walls (ledger G12, OPEN-UNVERIFIED: the classing is the drafter's)." % (nwall, len(BT), len(WALLS)), ""]
    wl += ["- **%s** %s Tests: %s." % (k.capitalize() + ".", WALLS[k], ", ".join("BT-%02d" % b for b in walls[k])) for k in WALLS]
    wl += ["", "Allowances that are tested only in the machine, because no bench measurement on file resolves them: each mirror's radius of",
           "curvature (0.3 to 5.4 ppb: about 10 pm of tilt across the used patch; BT-03, then BT-06 and BT-26), the fourth and last mirrors'",
           "response to heat (BT-03 bounds it), and the 17 nm lines' slide with focus (0.04 nm in all; BT-19 takes it on the model).", ""]
    out += wl
    out += ["## Coverage", "", "| Ledger row | Label | Build tests |", "|---|---|---|"] + ["| %s | %s | %s |" % (r, rows[r][4], ", ".join("BT-%02d" % b for b in v)) for r, v in cov_r.items()]
    out += ["", "Unverified or reported rows that BLUEPRINT.md cites and no test settles, with the reason:", ""] + ["- %s: %s" % kv for kv in sorted(EXEMPT.items())]
    out += ["", "| Budget allowance | Build tests |", "|---|---|"] + ["| %s | %s |" % (a.replace(":", " - "), ", ".join("BT-%02d" % b for b in v)) for a, v in cov_a.items()]
    open(HERE + '/BUILD_TESTS.md', 'w', encoding='utf-8').write("\n".join(out) + "\n")
    sh = ["<!-- SPEC SHEETS BEGIN (generated by blueprint/build_tests.py) -->", "## Specification sheets (rung 1)", "",
          "One sheet per subsystem: the design choice, the numbers already in the ledger, the acceptance test, and the build",
          "tests (`BUILD_TESTS.md`) that would confirm or kill them.", ""]
    for name, choice, nums, test, bts in SHEETS:
        sh += ["### " + name, "", "- **Design choice:** " + choice, "- **Numbers:** " + nums, "- **Acceptance test:** " + test, "- **Build tests:** " + ", ".join("BT-%02d" % b for b in bts), ""]
    sh += ["<!-- SPEC SHEETS END -->"]
    wb = "\n".join(["<!-- METROLOGY WALLS BEGIN (generated by blueprint/build_tests.py) -->"] + wl + ["<!-- METROLOGY WALLS END -->"])
    p = HERE + '/BLUEPRINT.md'; s = open(p, encoding='utf-8').read(); blk = "\n".join(sh)
    if "<!-- SPEC SHEETS BEGIN" in s: s = s[:s.index("<!-- SPEC SHEETS BEGIN")] + blk + s[s.index("<!-- SPEC SHEETS END -->") + len("<!-- SPEC SHEETS END -->"):]
    else: i = s.index("## Rung 2"); s = s[:i] + blk + "\n\n" + s[i:]
    if "<!-- METROLOGY WALLS BEGIN" in s: s = s[:s.index("<!-- METROLOGY WALLS BEGIN")] + wb + s[s.index("<!-- METROLOGY WALLS END -->") + len("<!-- METROLOGY WALLS END -->"):]
    else: i = s.index("## Walls that reading and calculation did not get past"); s = s[:i] + wb + "\n\n" + s[i:]
    open(p, 'w', encoding='utf-8').write(s)
if __name__ == "__main__":
    main(write="--check" not in sys.argv)

# The allowances, read (2026-12-11, chain 9 run 2)

Provenance, not the paper. Read by an automated reader on 2026-12-11; no person opened these pages. Every
figure below is REPORTED: an interested party's or an experimenter's own account, on the machine and date
named. Where only an abstract, a product page or search excerpts were read, that is said.

The question: version 1.5's overlay budget (budget/budget15.py) has 31 rows, 18 of them ALLOWANCES picked by
the drafter. The tenth referee found that the fifth to spare is lost if those 18 rows are 32% larger. Is there
a measured or specified figure for any of them?

## The short answer

No source read gives a row of a production EUV scanner's overlay budget. What was found: (a) how the maker's
overlay test is done; (b) figures from pre-production EUV tools of 2009-2011 and an older alignment sensor,
all several times LOOSER than the allowances; (c) the mask-flatness standard, which sources one row at
about the value chain 4 had before it was tightened; (d) evidence that reading the image through the optics
at every wafer is ordinary practice, with no repeatability figure. A real machine's error budget is not
published: that was already on the dossier's list of walls, and this reading did not move it.

## 1. How "dedicated chuck overlay" is measured

**Bits&Chips, January 2021 issue** (issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779; a trade
magazine article on ASML's NXT:2050i immersion scanner; read from a stored copy).
- The dedicated-chuck test uses a special overlay reticle with 7 x 7 measurement patterns: 49 marks in the
  first layer of an exposure field. A second layer is printed and the positions in the two layers are compared
  using the machine's ALIGNMENT SENSOR.
- A test typically exposes twelve wafers on one scanner, in three lots.
- Champion wafers on the NXT:2050i showed maximum overlay errors of 0.8 and 0.7 nm, against a specification of
  one nanometre. DUV-to-EUV cross-matching (six wafers, one layer on the NXT:2050i, one on an NXE:3400):
  champion 1.2 nm. NXT:1950i (2010): 3 nm. NXT:2000i: 1.4 nm.
- Pellicle deformation moves patterns 0.5-1 nm at the wafer; the correction model's error is 0.1-0.2 nm.
- NOT stated: whether the same reticle prints both layers (the article speaks of one reticle); the statistic
  behind "maximum"; the dose.

**ASML product pages** (asml.com, NXE:3400B and NXE:3400C; read 2026-12-10 and 2026-12-11).
- NXE:3400B: dedicated chuck overlay 1.4 nm, matched-machine overlay 2 nm; overlay "is measured over the whole
  field and over the whole wafer"; SMASH alignment sensors.
- NXE:3400C: 1.4 nm dedicated chuck, 1.5 nm matched; ORION sensor; in-situ measurement and correction "per wafer
  of the optics and stages"; at least 170 wafers an hour at 20 mJ/cm2, 135 at 30.

**Fomenkov (ASML), EUV Source Workshop, Prague 2018** (euvlitho.com/2018/S1.pdf). NXE:3400B: DCO < 1.4 nm,
MMO < 2.0 nm, focus control < 60 nm. Improvements listed for overlay: set-up and modelling; reticle stage
"improved clamp flatness"; wafer stage "flatter clamps, improved dynamics and stability"; optics aberrations.
Roadmap (matched overlay, throughput): NXE:3350B 2.5 nm at 125 wph; NXE:3400B 2.0 nm at 125. No breakdown.

**US patent 9,134,625 (ASML)**, background text: XT:1950 dedicated-chuck overlay 3.5 nm and matched 7 nm;
NXT 2.5 and 5.5 nm; a scanner-stability control accuracy of 2-3 nm; reticle alignment by a single or a dual
transmission image sensor, the dual being more accurate and slower.

**What this means for the dossier.** The maker's figure is a MARK-TO-MARK figure in resist, read by the
machine's own sensor, over the whole field and wafer. It supports the dossier's reading that the 1.4 nm is
measured between layers printed alike (U9's scope) without proving it: "one special reticle" is the article's
wording about an immersion machine, and the dose is not stated. It also means the maker's figure contains no
mark-to-device term at all. The dossier does NOT loosen anything on that account (ruling U13 stands: the
real pair is scored with the device patterns); it is recorded for the next referee and the author.

## 2. Mask (reticle) clamping and flatness on EUV tools

- **B. Lee et al. (Hynix), "Process Overlay Controllability in EUV Lithography", EUVL Symposium, October 2011**
  (euvlsymposium.lbl.gov/pdf/2011/pres/Byounghoon%20Lee.pdf; slides; tools named "ADT" and "PPT", i.e. the
  Alpha Demo Tool and a pre-production tool). Reticle clamping reproducibility "below 0.7 nm" (0.66 nm X,
  0.62 nm Y, from three days' values of 3.3-3.6 nm X and 6.5-6.9 nm Y). Statistic not stated. Wafer clamping:
  two pairs of values, 4.2 / 3.2 nm and 1.2 / 1.7 nm, for double exposures with and without re-clamping; which
  is which is not clear from the text read. Mask-dependent term < 2.5 nm; lens distortion 17.5 / 14.9 nm
  reduced to 3.8 / 6.1 nm.
- **L. Ren (SEMATECH), S. Raghunathan, J. Hartley (SUNY Albany), S. Bouten, S. Han, J. Zimmerman (ASML),
  O. Wood (GlobalFoundries), "EUVL Image Placement Error Analysis with a Rotatable Reticle: TIS and Overlay
  Results", poster P072, EUVL Symposium, slides dated 30 October 2009**
  (euvlsymposium.lbl.gov/pdf/2009/poster/P072_Ren_SEMATECH.pdf). On the Alpha Demo Tool: mask chucking
  repeatability over 7 days better than 1.9 nm (3 sigma, X and Y), INCLUDING the measurement's own error;
  chuck non-flatness 50 nm; mask 360 nm peak-to-valley in the pattern area; mask registration under 1.7 nm
  at the wafer. One hundred image-sensor readings on each of five marks are shown as distributions with no
  summary figure.
- **S. Raghunathan, J. Hartley, O. Wood, S. Halle, "Experimental determination of Image Placement Accuracy in
  EUV Lithography", EIPBN 2009 abstract 3A-3** (eipbn.org/abstracts/2009/papers/3A-3.pdf). Alpha Demo Tool,
  printed resist images read on an ASML XT:1700Fi: chucking repeatability 0.8 nm (maximum vector, three
  repeats); reticle chucking contributes about 1.2 nm (RMS) of image placement; a reticle non-flatness of 60 nm
  is estimated to give about 1.5 nm.
- **J. Zeuske, A. Mikkelson, R. Engelstad (University of Wisconsin-Madison), "Assessing the Mask Clamping
  Ability of a Low Thermal Expansion Material Chuck", EIPBN 2010 abstract P4-5**
  (eipbn.org/abstracts/2010/papers/P4-5.pdf). The EUV mask standard SEMI P37 specifies the flatness of the
  mask's front and back surfaces within 30 to 100 nm peak-to-valley, by class; the chucking standard
  (SEMI 4584 at the time) asks about 32 nm of the chuck; the chuck tested was about 50 nm peak-to-valley.
  The Fraunhofer IOF's page on its EUV chucks gives under 50 nm peak-to-valley.
- **Proc. SPIE 8322, 832202 (2012), "Progress in EUV lithography towards manufacturing from an exposure tool
  perspective"** (abstract only; imec's NXE:3100). Wafer and reticle are held by electrostatic chucks; any
  unflatness of reticle or clamp becomes a distortion on the wafer because the mask is lit at an angle; wafer
  clamping repeatability depends on the wafer type. No numbers in the abstract.

## 3. The wafer alignment sensor

- **"Integration of a new alignment sensor for advanced technology nodes"**, an SPIE proceedings abstract as
  indexed at cir.nii.ac.jp/crid/1873398392476757120 (authors, volume and year NOT confirmed from the page
  read; the abstract describes ASML's then-new sensor in three generations of tools). Alignment repeatability
  of about 1 nm (3 sigma) on shallow marks 25 nm deep, for several mark designs; long-term overlay stability
  under 11 nm. A weak-mark figure from an older sensor: an upper figure, not today's.
- **ASML, "Aligning lithography to the nanometer", 22 December 2021** (asml.com story on S. Mathijssen). The
  machine needs the wafer's position "to within fractions of a nanometer"; the ORION sensor has replaced the
  earlier SMASH since 2017. No figure in nanometres.
- **An SPIE abstract by ASML authors (I. Lyulina and co-authors, as shown on the SPIE author page)**: a sample
  scheme of about 60 marks estimates the wafer-grid model's parameters well. Used below as the number of marks.
- Not found: a reproducibility specification in nanometres for SMASH or ORION.

## 4. Reading the image through the optics

- **ASML patents on the transmission image sensor** (US 7,675,605; US 8,426,831; US 8,860,928): a grating on
  the wafer table with a photocell under it reads the aerial image of marks on the mask; the reading relates
  the mask's position to the table's. No repeatability figure.
- **SPIE abstract on the NXT:1980Di immersion scanner (ASML authors)**: before a wafer is exposed the reticle's
  deformation is measured during reticle alignment with in-line image sensors, from marks around the image
  field, and corrected; "wafer-by-wafer" reticle measurements are named. With the NXE:3400C page's "per
  wafer", this makes a through-the-optics reading at every wafer ordinary practice. It gives design position
  G24 a precedent as an IDEA. It gives no number for how well such a reading repeats, and the EUV sensor at
  0.05 nm remains a metrology wall.

## 5. Frame temperature and position sensors

- **US patent 6,819,425 (ASML)**, background: thermal deformation of the metrology frame "of the order of"
  0.5 nm is "not totally avoidable" in the systems of its day, for all their isolation. No time scale.
- Nothing new on position sensors: the best figure on file stays a standards laboratory's under 10 pm over
  minutes (G14), against the 4-6 pm the design asks over a lot.

## 6. Totals by machine generation (for scale)

- NXE:3300B: matched overlay to immersion about 3.5 nm (Peeters et al., Proc. SPIE 9048, 2014, abstract).
- NXE:3350B era: matched overlay to immersion below 2.5 nm "regularly achieved" (Pirati et al., abstract).
- NXE:3400B: "a new wafer clamp and improved scanner controls" (van de Kerkhof et al., Proc. SPIE 10143
  101430D, 2017, abstract).

## What could not be read or found

- Any row-by-row overlay budget of a production EUV scanner.
- A repeatability figure for the wafer clamp of an NXE:3400-class machine ("wafer load grid").
- A repeatability figure for an EUV image sensor.
- The alignment sensor's specified reproducibility.
- The SPIE papers behind the abstracts above (the SPIE Digital Library turns automated readers away).

## How the reading is used (budget/sourced17.py, ledger E52)

| Row | Carried in v1.5 | What was read | Used |
|---|---|---|---|
| mask height | 11 nm at the mask | best flatness class 30 nm peak-to-valley, so up to 15 nm either way | 15 nm: SOURCED (and 16 nm was the value before chain 4 tightened it) |
| wafer alignment | 0.20 nm | about 1 nm (3 sigma) per mark on weak marks; about 60 marks a wafer | MODEL: 1 nm x sqrt(3/60) = 0.22 nm mean over the wafer, 0.29 at its edge |
| mirror drift (three rows) | 0.20 nm | nothing | restored to 0.28 nm: still an allowance |
| frame drift | 0.10 nm over a lot | "order of 0.5 nm", an old patent, no time scale | restored to 0.15 nm: still an allowance; 0.5 nm run as the old-tool case |
| mask clamping | 0.10 nm | 0.62-0.66 nm, 0.8 nm, under 1.9 nm (2009-2011 tools) | still an allowance; 0.66 nm run as the old-tool case |
| wafer clamp | 0.20 nm | 1.2-4.2 nm (2011 tool, reading unclear) | still an allowance |
| the other eleven | as carried | nothing | still allowances |

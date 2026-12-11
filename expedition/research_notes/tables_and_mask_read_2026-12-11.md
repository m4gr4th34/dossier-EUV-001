# The tables, the dose and the mask's flatness, read (2026-12-11, chain 9 run 4)

Provenance, not the paper. Read by an automated reader on 2026-12-11; no person opened these pages except the
licensed paper noted below, whose text was searched by machine. Every figure is REPORTED.

## 1. Noise of a table's position sensor, and a table's following error

**Looked for:** a published noise figure for a wafer-table position sensor, or a moving-average / moving-standard-
deviation error of a production scanner's table, to anchor the 60 pm per sample the stage model assumes.

- **Heertjes, Butler, Dirkx, van der Meulen, Ahlawat, O'Brien, Simonelli, Teng and Zhao, "Control of Wafer
  Scanners: Methods and Developments", American Control Conference 2020, doi:10.23919/ACC45564.2020.9147464**
  (the licensed copy the author supplied; not in the repository). A tutorial. It says the short-stroke wafer
  table is controlled "at (sub) nanometer level" within a stroke of micrometres, the long stroke at the
  micrometre level by Lorentz motors on a magnet plate; its worked example samples at 5 kHz, with the table's
  first decoupling near 1 kHz; a frame torsion example gives 5 pm for 10 N. **It gives no figure for sensor
  noise and none for a table's moving-average error.**
- **Patents on the two error measures** (US 6,798,497; US 8,554,510, ASML; US 7,113,256): the moving average of
  the table error over the time a point spends in the slit is the overlay part, the moving standard deviation
  the blur part; one older patent gives 11 nm reduced to 5 nm (moving average) and 23 nm to 11 nm (moving
  standard deviation) for a machine of the early 2000s. US 8,554,510 says a good method to measure the machine's
  moving standard deviation "does not exist".
- **Not found:** any sensor-noise figure or table error of a current machine. The 60 pm stays an assumption.

## 2. Dose stability of an EUV source

- **Fomenkov, Brandt, Ershov, Schafgans, Tao, Vaschenko, Rokitski, Kats, Vargas, Purvis, Rafac, La Fontaine,
  De Dea, LaForge, Stewart, Chang, Graham, Riggs, Taylor, Abraham and Brown, "Light sources for high-volume
  manufacturing EUV lithography: technology, performance, and power scaling", Advanced Optical Technologies
  6(3-4), 173-186 (2017), doi:10.1515/aot-2017-0029** (open access; the first 100,000 characters read).
  Sources then ran at 50 kHz and were "capable of <0.5% dose error"; at 210 W on an NXE:3300B source the dose
  stability target of under +-0.5% (3 sigma) was met "with reduced dose margin"; earlier sources held their dose
  with about 30% (2013, 50 W) and 45% (2011, 10 W) of the power kept back for control. No pulse-to-pulse noise
  figure in what was read.
- **Brandt / Fomenkov (Cymer), EUVL Symposium poster, October 2011** (euvlsymposium.lbl.gov): dose stability
  by die over five wafers shown in classes under 1.0%, under 1.5% and over 1.5%, at 19 W.
- **What it means here:** the maker reports its source's DOSE, as delivered through its own control loop, to
  0.5% (3 sigma) - the whole of this design's dose allowance, not four fifths of it - and by keeping power back.
  The design's dose row is built differently (open-loop pulse noise averaged over the pulses on a point). Nothing
  read gives the pulse noise, so run 3's open entry stays open.

## 3. Mask flatness: mapping and compensation

- **Ballman, Lee, Dunn and Bean (Corning Tropel), "Error Analysis of Overlay Compensation Methodologies and
  Proposed Functional Tolerances for EUV Photomask Flatness", 2016** (corning.com, a conference paper; the venue
  is not named in the copy read). Height error dz gives an image shift dz x tan(angle) x reduction (6 degrees
  in their figure); current masks about 60 nm peak-to-valley. For their example mask: front-side flatness
  26.3 nm at the mask is 0.66 nm at the wafer, of which 0.31 nm is NOT correctable; the back side printing
  through, 24.4 nm, is 0.61 nm at the wafer, 0.29 nm not correctable; back-side slope (in-plane distortion)
  0.04 nm not correctable. "Not correctable" is what a 12th-order fit leaves: the smooth part is fed to the mask
  writer, which pre-distorts the pattern. Flatness instruments aim at a reproducibility under 1 nm (6 sigma),
  from about 3 nm. A roadmap table in the paper asks 8.6 nm of non-correctable flatness for the 7 nm node
  (16 nm half-pitch) with an overlay budget of 1.5 nm. The reader noted that the table's column for the
  correctable part did not line up; the non-correctable figures are as it reported them.
- **"Evaluation of photomask flatness compensation for extreme ultraviolet lithography", Photomask Technology
  2016, Proc. SPIE 9985, doi:10.1117/12.2240956** (abstract via NASA ADS; the same group). Specifications under
  10 nm for 2018; leading masks about 50 nm peak-to-valley; write compensation validated against printed wafers
  from a 2011 SEMATECH study.
- **Choi et al. (Samsung), "Image Placement Error due to non-Flatness of EUV Photomask: realistic approach and
  correction technique", EUVL Symposium poster MA-P06, 2007/2006** (euvlsymposium.lbl.gov): the flatness part is
  "pre-correctable during e-beam writing".
- **Goyal et al. (Intel), "Compensation of overlay errors due to mask bending and non-flatness for EUV masks",
  Proc. SPIE 2009** (abstract): masks are written unclamped and bent, about 15 nm of overlay error if not
  compensated; compensation in the writer from models of bending and non-flatness.
- **US patent 10,552,569 (GlobalFoundries), background:** most blanks do not meet the flatness specification
  and need mask-write compensation.
- **What it means here:** mapping a blank's flatness and correcting for it in the mask writer is established
  practice, and one vendor paper puts what it leaves at about half of the uncorrected error on a 2016 mask.

## 4. Force that varies with position

- **"Force Ripple Attenuation of 6-DOF Direct Drive Permanent Magnet Planar Levitating Synchronous Motors",
  IEEE Transactions on Magnetics (2015), doi:10.1109/TMAG.2015.2461611** (abstract via a library index; authors
  not shown on the page read). Measured force ripple of a planar levitating motor 1.1% with plain magnet arrays,
  0.12% with split and spaced arrays.
- **Patents** (US 2008/0067968, Nikon; US 9,013,134): force ripple and side force of linear motors are identified
  and compensated by a map over position.
- A research motor, not a scanner's. A first run that put these two ripples straight onto the table gave 3.3 nm
  and 31 nm between two layers: that is what a table driven DIRECTLY by such a motor would see, and it is
  recorded as a rejected design, not as the budget. The design's fine stage is given an allowance of 100 parts
  per million of position-dependent force; the two measured figures are 12 and 110 times that.

## How the reading is used (budget/rows17.py, ledger E54)

| Row | Before | What was read | Used |
|---|---|---|---|
| mask height | 15 nm, the standard's best class | mapping and write compensation leave about half | 8.1 nm: SOURCED from the 2016 example mask |
| the two tables | assumed sensor and force noise | no noise figure found | relabelled; unchanged in size |
| force varying with position | not modelled | 1.1% plain, 0.12% with split magnets (a planar motor) | an ALLOWANCE of 100 ppm on the fine stage, in the model; the measured figures as a rejected direct-drive case |
| dose | pulse noise 1.5% assumed | dose 0.5% (3 sigma) through the maker's loop | open entry stays open |

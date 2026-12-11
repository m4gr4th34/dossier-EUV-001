# The things the claim rests on, read (2026-12-11, chain 9 run 5)

Provenance, not the paper. Read by an automated reader on 2026-12-11 (search excerpts, abstracts, slides and patent
text; no person opened these pages). Every figure is REPORTED. Where a page was not retrieved, that is said.

## 1. Vibration isolation (ledger U23)

- **Heertjes, Butler, Dirkx, van der Meulen, Ahlawat, O'Brien, Simonelli, Teng and Zhao, "Control of Wafer
  Scanners: Methods and Developments", American Control Conference 2020, doi:10.23919/ACC45564.2020.9147464.**
  The measurement frame stands on air mounts; "the airmount isolation frequency is selected as low as possible to
  optimally block base frame disturbances, typically 0.5 Hz".
- **Heertjes, Sahin, van de Wouw and Heemels, IEEE Transactions on Control Systems Technology 21(3), 626 (2013)**
  (authors as indexed; a copy at vandewouw.dc.tue.nl): a laboratory metrology frame of 289.3 kg on pneumatic
  isolators with a passive natural frequency of 3.24 Hz.
- **Use:** the design carried a 1.5 Hz corner. The typical figure the maker's engineers give is 0.5 Hz.

## 2. Illuminator and the change of pole setting (U24)

- **Zimmermann, Gräupner, Gehrke, Winkler (Carl Zeiss SMT), Hennerkes and Hsu (ASML Brion), "Flexible
  illumination for ultra-fine resolution with 0.33 NA EUV lithography", 2016 International Symposium on Extreme
  Ultraviolet Lithography, Hiroshima, 24 October 2016** (slides, euvlsymposium.lbl.gov/pdf/2016/Oral/Mon_S3-3.pdf).
  The Starlith 3300 illuminator: an "actuated fly's eye unit enables lossless setting changes"; one field facet
  addresses two pupil channels; "min PFR ≈ 40%" without loss (PFR: pupil fill ratio); smaller fills "by switching
  off pupil channels, reducing the illuminator efficiency" (an example at 78%). The newer generation: one field
  facet addresses many channels, "min PFR ≥ 20%" at full illuminator efficiency. No facet counts, no time for a
  change of setting.
- **"Design of an all-facet illuminator for high NA EUV lithography exposure tool", arXiv:2506.15558** (authors not
  shown in what was read): a simulated design with a transmission of 35.32%, said to be at least 39% above other
  illuminators. A design study, not a machine.
- **Use:** this design's poles fill 13.3% and 12.9% of the pupil, below the smallest fill the maker reports as free
  of loss. If channels are switched off in proportion, the efficiency is 13.3 / 20 = 67% and 65%: the 66%
  allocation, by inference. On the older kind (40%) it would be 33%.

## 3. Fine-stage actuators (U25)

- **"Voice coil actuator basics", Linear Motion Tips (trade article):** the force is "fairly constant throughout
  the stroke length, with a small dropoff, typically less than 5 percent, at the ends of stroke".
- **Vrijsen, Jansen and Lomonova, "Comparison of linear voice coil and reluctance actuators for high-precision
  applications", 14th International Power Electronics and Motion Control Conference (EPE-PEMC 2010), S3-29 to
  S3-36:** compares the force variation of short-stroke actuators over a stroke of 1 mm. Identity only: the page
  with the figures was not retrieved.
- **US patent 9,507,276:** "usually voice coil (Lorentz) actuators are applied for high-precision applications,
  because of the low variation of the force with motion".
- **Heertjes et al. 2020 (above):** the long stroke is controlled at the micrometre level, the short stroke at the
  (sub) nanometre level.
- **Use:** a first design by hand (budget/packages17.py). The half-stroke of 1 mm is assumed; the temperature
  coefficients of magnets used for the gain's drift are textbook values, not read for this dossier.

## 4. The image sensor on the wafer table (U26)

- **"The impact of the reticle and wafer alignment mark placement accuracy on the intra-field mask-to-mask
  overlay", Photomask Japan 2019, Proc. SPIE 11178, 111780R, doi:10.1117/12.2535900** (abstract; the authors were
  not shown in what was read; the full text asked for a permission nobody was there to give). A 0.58 nm mismatch
  between mask registration and what the scanner prints is split into "the reproducibility of the reticle
  alignment of the scanner (~0.43-nm after 10 wafers averaging)" and a sampling difference of about 0.39 nm. The
  scanner has both a transmission image sensor and a parallel lens-interferometer sensor for mask alignment.
- **US patent 9,134,625:** in production one image sensor is used for mask alignment to save time, though two are
  more accurate.
- **Use:** the only repeatability figure found for a sensor of this kind. It is for mask alignment marks on a
  deep-ultraviolet machine, and it is about ten times the 0.045 nm the design asks of one reading.

## 5. Mask writing and a corrector after it (U27)

- **"Multi-beam mask writer MBM-4000 for high-NA EUV era", 40th European Mask and Lithography Conference, Proc.
  SPIE 13787 (2025)** (abstract; NuFlare): "global position accuracy of 0.99 nm (3σ)", local dose-related width
  uniformity 0.41 nm.
- **IMS Nanofabrication's multi-beam writers:** the second-generation tool "offers a local placement of 1.3 nm and
  a global placement of 1.5 nm" (as quoted in a TU Wien thesis on modelling the writer; the MBMW-201 is described
  in JM3 23(1) 011205 (2024) as used for EUV masks of the 7, 5 and 3 nm nodes).
- **Carl Zeiss SMT, ForTune EUV (product page and portfolio brochure):** a laser tool that writes strain into a
  finished mask to move its pattern ("RegC"), offered for EUV masks with a 70 nm backside coating; "improves
  On-Product Overlay (OPO) by 0.2-0.5nm on top of scanner correction". A co-optimisation with the scanner's own
  corrections is in Proc. SPIE 9778 (2016), doi:10.1117/12.2219291.
- **Use:** the 0.25 nm at the wafer the design carries for one mask is what a 2025 writer is reported to do; the
  writers of the 7 nm node's own time give 0.375 nm.

## 6. Contamination: mirrors, particles, pellicles (U28, U29)

- **Meiling, Banine, Kürz and others (ASML, Zeiss, TNO), "The EUV Program at ASML: an update", SPIE 2003** (a copy
  at publications.tno.nl; the volume was not shown in what was read): "lifetime target for EUV optical systems
  [of] 30,000 hours of exposures"; "the system is out of specification, if an irreversible reflectivity loss of
  more than 1 % per mirror occurs", about 10% of the system's transmission.
- **Mertens and others, "Progress in EUV optics lifetime expectations", Microelectronic Engineering 73-74 (2004)**
  (abstract): the same 30,000 h; without measures, a few hours.
- **van Kampen (ASML Research), "EUV optics lifetime", workshop at the University of Twente, 10 November 2016**
  (slides): "1% loss per mirror: 10% loss in tool productivity"; "5 atomic layers C or 0.2 atomic layers Sn".
- **"Advanced particle contamination control in EUV scanners", Proc. SPIE 10957, 109570U (2019),
  doi:10.1117/12.2514874** (abstract; ASML): added particles on the mask counted per 10,000 wafers; a particle of
  about 52 nm at the mask is the damage threshold for the 7 nm node; two paths, a pellicle or a clean machine.
- **Yen (ASML), 2018 EUVL Workshop, Berkeley, 14 June 2018** (slides, euvlitho.com/2018/P3.pdf): 50 per 10,000
  wafers on the NXE:3350B, a tenfold improvement in 2017, under 1 per 10,000 expected in 2018; a pellicle of more
  than 83% transmission, 116 wafers an hour measured with it.
- **Fomenkov (ASML), Source Workshop, Amsterdam, 5 November 2019** (slides, euvlitho.com/2019/S1.pdf): about 1 per
  10,000 against a target of under 1; pellicle film 83% now, 90% the target; dose margin 10%; "99.90% fields
  meeting dose spec" at 250 W.
- **Use:** the first numbers for contamination in this design, taken as requirements. They cost light: eleven
  reflections each 1% down is 10.5% less at the wafer.

## 7. Dose (U30)

- **Brandt, Fomenkov, Farrar and others (Cymer), "CO2 / Sn LPP EUV Sources for device development and HVM", SPIE
  Advanced Lithography 2013** (a copy at cymer.com): "dose stability target of <±0.2% 3σ has been validated" at
  40 W with "closed-loop active dose control"; about ±0.1% with no energy excursions; die exposures of 2 seconds;
  "yield is defined as dose stability <±0.5%"; about 50 kHz.
- **"Clean and stable LPP light source for HVM inspection applications", Proc. SPIE (2014),
  doi:10.1117/12.2046416** (Adlyte; abstract): "pulse-to-pulse EUV energy stability ... equals 3% (σ)"; 0.86% when
  averaged over 0.1 s. Other laser-plasma sources read give 4.7% to 6.8%.
- **US patent 9,755,396 (ASML):** dose is controlled pulse by pulse or by modulating pulses; the margin this takes
  "reduces the effective EUV power".
- **Use:** no pulse-to-pulse figure of the maker's source was found. The raw figures of other sources are two to
  four times the 1.5% this design assumed, so averaging raw pulses is not a design; the dose has to come from the
  source's own closed loop, whose reported result (0.2% to 0.5%) brackets what the budget can take (0.35%).

## 8. Mirror heaters, zone light, cooling (U31)

- **Patents:** WO 2012/013747 (Carl Zeiss SMT, "EUV exposure apparatus": a heater and temperature control to hold
  mirrors where their expansion is zero); US 11,156,922 (infrared pre-heaters turned down as the absorbed exposure
  light rises); US 12,353,141 (heating an optical element by sectors); US 9,207,541 (measuring a mirror's
  temperature and actuating it thermally; names pole settings and diffraction orders as the cause of uneven
  heating); US 12,078,938 (ASML: a mirror heating model that predicts aberrations); US 7,591,561 (a liquid-cooled
  mirror with laminar flow, since turbulent flow shakes the mirror); US 9,195,151 (Carl Zeiss SMT: water in
  channels is a source of vibration).
- **"Thermal Control Systems in Projection Lithography Tools: A Comprehensive Review", Micromachines (2025)**
  (open access, PMC12388758; authors not shown in what was read): multilayer mirrors absorb 35-40% of the light;
  infrared heating structures are the practice in EUV optics.
- **Not found:** any power, steadiness or accuracy figure for the heaters, for the knowledge of each mask's light,
  or for mirror cooling. These packages stay open.

## What a search did not retrieve

The full text of the SPIE paper in section 4 (a permission request went unanswered) and the page with the figures
of the actuator comparison in section 3.

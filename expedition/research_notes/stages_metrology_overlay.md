# Mechatronics, positioning, metrology and overlay/focus control of ASML EUV scanners (NXE:3400C/3600D/3800E, EXE:5000/5200B) — state as of December 2026

Reading notes for the report writer
- Every number is tagged with tool model, date and whether it is a SPEC (ASML spec/roadmap value), DEMO (measured/demonstrated result), or PRESS (trade-press report of an ASML/customer statement).
- "Primary" = ASML / Zeiss / Intel authored document or ASML-authored conference slides. "Secondary" = trade press, analyst blog, Wikipedia, independent preprint.
- Access limits this session: SPIE Digital Library pages (including the key paper van Schoot et al., "Next step in Moore's law: high NA EUV system overview and first imaging and overlay performance", J. Micro/Nanopattern. Mater. Metrol. 24(1) 011009, 6 Dec 2024, DOI 10.1117/1.JMM.24.1.011009, and van Schoot et al., JM3 16(4) 041010, 2017) returned a bot wall and could NOT be read. ASML product pages render their headline spec digits as placeholders, so only text and the quoted dose were readable. Hans Butler's IEEE Control Systems Magazine 2011 paper and the Munnig Schmidt et al. textbook were not retrievable. Anything that depends on those is listed under Gaps, not as a finding.
- Source key (full identities) is at the end of the last section.

## 1. Wafer stage and reticle stage architecture in vacuum (maglev planar motors, accelerations, MA/MSD, dual-stage concept)

### Takeaway
NXE/EXE scanners use magnetically levitated, electromagnetically driven dual wafer stages (two tables: one measured while the other is exposed) with a balance mass, plus a reticle stage that must scan 4x (NXE) or 8x (EXE, scan direction) faster than the wafer. ASML's published headline accelerations are 8 g (wafer) and 32 g (reticle) for the High-NA EXE platform, i.e. 2x and 4x the NXE values; the only published stage-accuracy number found is a 2017 High-NA mask-stage short-stroke test of 0.37 nm MA-Y against a <1.1 nm requirement.

### Cited Findings
- EXE (High-NA) wafer stage accelerates at 8 g, stated as twice the NXE wafer stage; EXE reticle stage accelerates at 32 g, stated as four times the NXE reticle stage; ASML's analogy is a race car reaching 100 km/h in 0.09 s. (Primary, ASML story, 2024; platform-level statement, not tied to 5000 vs 5200B.) — [ASML, "5 things you should know about High NA EUV lithography", 2024](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv)
- The same ASML page gives the reason: anamorphic 4x/8x demagnification halves the exposure field relative to NXE, so twice as many exposures per wafer are needed and the stages were sped up to protect productivity. — [ASML, "5 things..." 2024](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv)
- Design targets published in 2017, repeated in 2021 and 2022: wafer-stage acceleration ~2x and mask-stage acceleration ~4x relative to NXE. (Primary, ASML/Zeiss slides.) — [van Schoot et al., "High-NA EUV lithography enabling Moore's law in the next decade", EUVL Workshop, Berkeley, 15 Jun 2017](https://www.euvlitho.com/2017/P22.pdf); [Mastenbroek & van Schoot, "High-NA EUV Progress and Outlook", EUVL Workshop, 8 Jun 2021](https://www.euvlitho.com/2021/P3.pdf); [van Schoot, "High NA EUV: Getting closer to introduction", EUVL Workshop, 7 Jun 2022](https://euvlitho.com/2022/P3.pdf)
- DEMO (2017, High-NA mask stage short-stroke test rig): measured positioning accuracy 0.37 nm MA-Y versus a requirement of <1.1 nm; actuator force listed as 1.2x the reference design; an improved reticle-stage motor is shown at about 9x reference power (stage power scales with acceleration, mass and motor resistance). — [van Schoot et al., EUVL Workshop 2017](https://www.euvlitho.com/2017/P22.pdf)
- Jan van Schoot (ASML director of systems engineering) describes the High-NA wafer and reticle stages as nanometre-precision stages with acceleration improved by a factor of four, and states that a non-anamorphic 8x/8x design would have dropped throughput below 100 wph. Field: about 26 x 16.5 mm vs 26 x 33 mm. — [van Schoot, IEEE Spectrum, 29 Jul 2023 (Sept 2023 print)](https://spectrum.ieee.org/high-na-euv)
- High-NA throughput model input: 188 half fields per wafer; "fast stages" enable 220 wph on that basis (2022 roadmap value). — [van Schoot, EUVL Workshop 2022](https://euvlitho.com/2022/P3.pdf)
- NXE platform architecture as defined in 2009 (NXE:3100 generation): dual planar wafer stage with a balance mass and electrostatic clamp; reticle stage derived from the Alpha Demo Tool and TWINSCAN designs with an electrostatic clamp and new X/Y reticle masking (REMA); in-vacuum wafer robot, load-lock and pre-aligner; 6-slot internal reticle library. — [Stoeldraijer, Ockwell, Wagner, "EUVL into production – Update on ASML's NXE platform", 2009 International EUVL Symposium, Prague](https://euvlsymposium.lbl.gov/pdf/2009/pres/O_ET-01_Stoeldraijer_ASML.pdf)
- DSPE's report of a visit to ASML (29 Mar 2018) describes the NXE stages as running on magnetic bearings with integrated electromagnetic drives (older tools used air-bearing slides with linear motors), and confirms two wafer tables on the NXE wafer stage so one wafer is prepared while the other is exposed. — [DSPE, "Event report – DSPE Precision-in-Business day at ASML", 2018](https://dspe.nl/wp-content/uploads/2020/08/cdd10e72319242c2bdafde350b68de00.pdf)
- ASML's generic mechatronics page (not EUV-specific): wafer tables are magnetically levitated and accelerate up to 7 g; the 2008 NXT platform stages reach 5 g; the dual-stage TWINSCAN concept dates from 2000; the reticle stage accelerates up to 150 m/s^2 (15 g) while the wafer stage accelerates 5 g in the opposite direction; synchronisation is described as nanometre- and nanosecond-level. — [ASML, "Mechanics & mechatronics"](https://www.asml.com/en/technology/lithography-principles/mechanics-and-mechatronics)
- NXE:3800E (first installs March 2024) received a new "bottom module" shared with the EXE platform, including a new wafer handler and faster wafer stages. — [ASML NXE:3800E product page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-nxe-3800e); [P. van Gerven, "ASML's high-NA EUV technology is seeping into low-NA tools", Bits&Chips, 19 Mar 2024](https://bits-chips.com/article/asmls-high-na-euv-technology-is-seeping-into-low-na-tools)
- NXE:3800E higher-acceleration wafer stages had passed >50 million reliability cycles by mid-2023 (no acceleration value given). — [R. Maas, "EUV Industrialization", EUVL Conference 2023 (slides credit Lercel, Smeets, Young)](https://euvlitho.com/2023/P62.pdf)
- A wafer-stage component designed by ASML for hydrogen switching must survive 10 g accelerations and magnetic crosstalk from the wafer stage, which bounds the acceleration environment on the moving stage. — [R. Donose (ASML), "Fast contactless hydrogen valve for wafer stage application", DSPE DPPM case, 2020](https://dspe.nl/knowledge/dppm-cases/fast-hydrogen-valve-for-wafer-stage-application)
- Illustrative (simulation, not a machine spec): an ASML/TU Eindhoven feedforward-control paper co-authored by Hans Butler models a wafer positioner as long-stroke 80 kg + short-stroke 5 kg + wafer table 1 kg, with long-stroke limits 1 m/s, 100 m/s^2, jerk 2x10^4 m/s^3 and snap 2x10^7 m/s^4. — [Bosman Barros, Butler, van de Wijdeven, Tóth, "On feedforward control of piezoelectric dual-stage actuator systems" (TU/e – ASML)](https://core.ac.uk/download/492634444.pdf)
- High reticle-stage acceleration excites pellicle membrane resonances; ASML tests this with high-speed cameras. — [DSPE event report, 2018](https://dspe.nl/wp-content/uploads/2020/08/cdd10e72319242c2bdafde350b68de00.pdf)

### Inferences
- NXE accelerations implied by ASML's own ratios: wafer stage ~4 g (8 g / 2) and reticle stage ~8 g (32 g / 4). This is arithmetic on ASML's statement, not a published NXE spec; note the NXE:3800E has since inherited the faster EXE-derived wafer stage, so "NXE" in ASML's comparison most likely means NXE:3400/3600.
- Check of ASML's analogy: 100 km/h in 0.09 s = 27.8 m/s / 0.09 s = 309 m/s^2 = 31.5 g, consistent with 32 g.
- Time budget per field: NXE:3800E at 220 wph gives 16.4 s per wafer; EXE:5200B at 175 wph gives 20.6 s per wafer, and with 188 half fields that is ~0.11 s per field for step + settle + scan (ignoring wafer-exchange and alignment overhead, so the real per-field time is shorter). This is why acceleration and settling, not scan speed alone, set throughput.
- If the 2017 mask-stage requirement (<1.1 nm MA) is quoted at reticle level, it corresponds to ~0.14 nm at wafer level in the 8x scan direction (0.37 nm measured → ~0.05 nm). The slide extract does not say at which level the number is defined, so treat this as a bound, not a fact.

### Gaps
- No primary source retrieved gives MA/MSD specs (nm) for NXE:3400C/3600D/3800E or EXE wafer stages, settling times, or scan speeds (mm/s). Butler, "Position Control in Lithographic Equipment", IEEE Control Systems Magazine 31(5), 2011, and Munnig Schmidt/Schitter/Rankers, "The Design of High Performance Mechatronics", were not retrievable; any MA/MSD figures attributed to them would be UNVERIFIED.
- Long-stroke/short-stroke partitioning, motor type detail (moving-magnet vs moving-coil planar motor), cable slab/umbilical design and balance-mass mass ratio for NXE/EXE: not found in any accessible primary source. The 2009 ASML slide confirms "dual planar stage with balance mass" only.
- "Reticle stage 4x faster" is a consequence of 4x magnification (8x in scan for EXE); no source with actual reticle scan speed was found.

## 2. Position metrology: interferometers vs encoders, resolution, metrology frame, vibration isolation

### Takeaway
ASML publicly states only that wafer position is sampled about 20,000 times per second with sensors accurate to roughly 60 pm; the High-NA platform got new frames for better thermal and dynamic control, and a ~21 t base frame. Which stage-position sensor technology (plane-mirror interferometers vs 2D grid-plate encoders) each EUV model uses could not be confirmed from a primary source this session.

### Cited Findings
- Wafer position is measured about 20,000 times per second, with sensors accurate to around 60 pm (generic ASML statement, not model-specific; ASML compares 60 pm to less than a silicon atom). — [ASML, "Mechanics & mechatronics"](https://www.asml.com/en/technology/lithography-principles/mechanics-and-mechatronics)
- On the DUV NXT:2050i the metrology frame ("metaframe") carries the projection lens and the grid plates read by the wafer-stage encoders; stage stiffness and integrated damping were increased, cutting overlay errors by more than 2x. (DUV reference architecture; quoted from ASML's Bart Paarhuis.) — [R. Raaijmakers, "ASML reduces DUV overlay error to 1 nanometer", Bits&Chips 01/2021](https://issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779)
- EXE platform: new frames with improved thermal and dynamic control to carry the larger optics; improved wafer metrology said to give a 2–3x improvement in overlay/focus (2017 and 2021 slides) or 1.5–2x (2022 slide). — [van Schoot et al., EUVL Workshop 2017](https://www.euvlitho.com/2017/P22.pdf); [Mastenbroek & van Schoot, 2021](https://www.euvlitho.com/2021/P3.pdf); [van Schoot, 2022](https://euvlitho.com/2022/P3.pdf)
- EXE:5000 base frame: about 6 m x 2.5 m x 2.5 m, about 21,000 kg; robotic electron-beam welding takes ~3 days per frame versus ~4 weeks conventionally. — [Mastenbroek & van Schoot, EUVL Workshop 2021](https://www.euvlitho.com/2021/P3.pdf)
- EXE optics metrology quality cited in the same deck: mirror figure below 1 nm and roughness under 61 pm rms (as extracted from the slide; treat the exact definition with care). — [Mastenbroek & van Schoot, 2021](https://www.euvlitho.com/2021/P3.pdf)
- NXE:3100 projection optics (2009): six mirrors, 4x reduction, wavefront <0.7 nm rms after adjustment, interferometer reproducibility 0.1 nm. — [Stoeldraijer et al., EUVL Symposium 2009](https://euvlsymposium.lbl.gov/pdf/2009/pres/O_ET-01_Stoeldraijer_ASML.pdf)
- Interferometer mirrors, sensors and fiducials inside the scanner are named as surfaces needing in-situ hydrogen-radical/ion cleaning, which confirms that interferometer optics operate inside the EUV vacuum. — [van de Kerkhof et al., "Miniature Plasma Source for In-Situ Scanner Cleaning", arXiv:2106.09944, 18 Jun 2021](https://www.arxiv.org/abs/2106.09944)
- Secondary/low-authority: an independent 2026 preprint describes the EXE:5000 stages as in-vacuum maglev tracked by laser interferometers with sub-nanometre precision, with dual-zone feed-forward thermal compensation. Not ASML-authored; unverified. — [A. Lo Magro, "The High-NA EUV Lithography: Architecture and Operation in ASML TwinScan EXE:5000 Systems", engrXiv, 17 Jun 2026, DOI 10.31224/7350](https://engrxiv.org/preprint/view/7350)

### Inferences
- 20 kHz sampling with a ~1 m/s-class stage means the stage travels ~50 µm between position samples; nanometre tracking therefore depends on trajectory feedforward (acceleration/jerk/snap) and on reproducibility, with feedback handling only the residual. (The 1 m/s figure is the illustrative limit in the Butler co-authored model above, not a published NXE scan speed.)
- 60 pm sensor accuracy against a 0.9 nm MMO spec means position sensing is budgeted at well under 10% of the overlay number; the dominant terms must lie elsewhere (thermal, clamping, alignment-mark, matching).

### Gaps
- Interferometer vs encoder per model (NXE:3400C/3600D/3800E/EXE) — not confirmed by a primary source. Do not state as fact.
- Metrology-frame material (Zerodur / low-CTE), airmount/active vibration isolation details, and mirror-to-sensor-frame referencing (Zeiss sensor frame / force frame, picometre mirror position control) were not found in accessible primary sources; the Zeiss EMLC 2019 paper retrieved covers imaging only.

## 3. Reticle–wafer synchronisation through the arc slit; fading; real-time correction of mirror and stage errors

### Takeaway
ASML describes synchronisation as nanometre-and-nanosecond-level with the two stages moving in opposite directions, and the NXE:3800E adds in-situ measurement with per-wafer correction of optics and stages; quantitative fading (MSD) budgets were not accessible.

### Cited Findings
- Reticle and wafer move in opposite directions through a narrow slit of light, with motion that must be synchronised to the nanometre and nanosecond. — [ASML, "Mechanics & mechatronics"](https://www.asml.com/en/technology/lithography-principles/mechanics-and-mechatronics)
- Anamorphic High-NA optics: 4x demagnification in the slit (X) direction and 8x in the scan (Y) direction, so the reticle scans 8x the wafer speed; field 26 x 16.5 mm. — [ASML, "5 things..." 2024](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv); [Hsu & Liu, "Challenges of anamorphic high-NA lithography and mask making", Adv. Opt. Techn. 6(3-4):293–310, 2017, DOI 10.1515/aot-2017-0024](https://www.frontiersin.org/articles/10.1515/aot-2017-0024/pdf)
- The EUV exposure slit is arc-shaped. (Secondary.) — [Wikipedia, "Extreme ultraviolet lithography"](https://en.wikipedia.org/wiki/EUVL)
- NXE:3800E uses in-situ measurements and per-wafer correction of the optics and stages, plus mirror-heating mitigation to reduce aberrations and improve stability. — [ASML NXE:3800E product page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-nxe-3800e)
- EXE scanners include a wavefront metrology subsystem; the EXE:5200B projection optics were developed with ZEISS SMT to lower aberrations and improve imaging and overlay. — [van Schoot, EUVL Workshop 2022](https://euvlitho.com/2022/P3.pdf); [ASML EXE:5200B product page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5200b)
- EUV pulses arrive at 50 kHz (20 µs period, <100 ns pulses), bursts of ~5,000 pulses; the reticle mini-environment contains masking blades and uniformity-correction fingers. — [van de Kerkhof et al., "EUV-induced hydrogen plasma: pulsed mode operation and confinement in scanner", JM3 20(3) 033801 (2021); arXiv:2105.10029](https://arxiv.org/pdf/2105.10029)
- Secondary: a 5 mm exposure slit is quoted for the EXE:5000 in the independent preprint. Unverified. — [Lo Magro, engrXiv 2026](https://engrxiv.org/preprint/view/7350)

### Inferences
- With a 50 kHz source and a ~1 m/s-class wafer scan, the wafer moves ~20 µm between pulses, so each resist point integrates on the order of 100+ pulses across a millimetre-scale slit; position error during that window splits into its mean (MA → overlay) and its spread (MSD → fading/contrast loss). This is the standard framing but the numeric budget is not sourced here.

### Gaps
- No accessible primary source gives MSD/fading budgets, slit dimensions, or the control architecture (which element is master/slave, how mirror motion is fed to the stages). Butler 2011 is the standard reference but was not retrieved.

## 4. Alignment and levelling (SMASH/ORION, marks per wafer, level sensor, height map, reticle alignment TIS/ILIAS)

### Takeaway
ORION, a multi-colour diffraction-based sensor, replaced SMASH from 2017 and is ASML's alignment platform on both DUV and EUV; wafers arrive with ~80 µm placement error and are aligned to sub-nanometre using tens of marks. EUV-specific level-sensor and mark-count numbers were not found; the DUV NXT:2050i measures 55 marks at full throughput.

### Cited Findings
- Wafers enter the scanner positioned to only about 80 µm; the alignment sensor must then locate them to fractions of a nanometre; tens of alignment marks are used for wafer positioning (over 1,000 for overlay metrology); the sensor uses multiple colours because tilted/asymmetric marks give colour-dependent positions. — [ASML, "Aligning lithography to the nanometer" (Fellow Simon Mathijssen), 22 Dec 2021](https://www.asml.com/en/news/stories/2021/fellow-simon-mathijssen-aligning-lithography-nanometer)
- ORION replaced SMASH starting in 2017 and is used on DUV and EUV systems; ASML calls it more accurate and less sensitive to process-induced mark deformation. — [ASML, Mathijssen story, 2021](https://www.asml.com/en/news/stories/2021/fellow-simon-mathijssen-aligning-lithography-nanometer)
- NXE:3100 baseline (2009): vacuum-compatible SMASH alignment sensor and XT-type level sensor; TIS and ILIAS image/wavefront sensors carried over from the XT principle and adapted to vacuum. — [Stoeldraijer et al., EUVL Symposium 2009](https://euvlsymposium.lbl.gov/pdf/2009/pres/O_ET-01_Stoeldraijer_ASML.pdf)
- DUV reference (NXT:2050i, 2020–21): 55 alignment marks measured at 295 wph (vs 20 at that speed without the speed-up measures); a wafer height map is measured before each exposure and height differences can reach ~1,000 nm. — [Raaijmakers, Bits&Chips 01/2021](https://issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779)
- High-NA focus context: depth of focus falls by 64% going from 0.33 to 0.55 NA (Rayleigh scaling); ASML at SEMICON Taiwan 2026 cited an expected usable focus range of 30 nm or more for High-NA. — [Hsu & Liu, Adv. Opt. Techn. 2017](https://www.frontiersin.org/articles/10.1515/aot-2017-0024/pdf); [TechNews (Taiwan), 1 Sep 2026, reporting Greet Storms (ASML)](https://technews.tw/2026/09/01/high-na-euv-moving-towards-the-era-of-high-volume-production/)
- High-NA wafer metrology (alignment + levelling) was specified to deliver a 2–3x overlay/focus improvement over NXE. — [van Schoot et al., 2017](https://www.euvlitho.com/2017/P22.pdf)

### Inferences
- Aligning from ~80 µm to <1 nm is a dynamic range of roughly 10^5 in a few seconds per wafer, done on the measure side of the dual stage while the other wafer is exposed.
- A ≥30 nm focus window with ~1,000 nm of raw wafer topography implies levelling must remove >97% of height variation; this is arithmetic on two separately sourced numbers (one DUV, one High-NA) and is illustrative only.

### Gaps
- ORION wavelengths/channel count, number of marks measured per wafer on NXE:3800E/EXE, EUV level-sensor type (UV LS) and focus-uniformity specs, per-field/intra-field correctables (CPE, higher-order) for EUV: no accessible primary source this session.

## 5. Clamps, burls, wafer/reticle heating, fall-on defects and pellicle, hydrogen ambient, dynamic gas lock

### Takeaway
Because the tool runs in ~5 Pa of hydrogen rather than air, wafers and reticles are held by electrostatic clamps; hydrogen is also used on the wafer stage as a heat-transfer gas and (in ASML patents and High-NA slides) in a "cooling hood" beside the slit that pulls a few watts out of the wafer. Pellicles now exceed 90% transmission at 380 W.

### Cited Findings
- Scanner background gas is hydrogen at roughly 5 Pa (modelled over 1–10 Pa); it is chosen for low EUV absorption and because EUV-generated H radicals/ions keep mirrors self-cleaning; plasma density ~10^15 m^-3, ion energies below ~10 eV at the reticle, and the electrically floating reticle charges to about +30 V during a pulse. — [van de Kerkhof, Yakunin, Astakhov, van Kampen, van der Horst, Banine, JM3 20(3) 033801 (2021); arXiv:2105.10029](https://arxiv.org/pdf/2105.10029)
- An EUV tool consumes about 600 slm of hydrogen (table value 660 Nl/min); recovery systems return 70–80%. — [C. Bailey (Edwards), "Hydrogen Recovery in EUV Lithography", Semiconductor Digest, Apr/May 2023, pp. 23–26](https://www.edwardsvacuum.com/content/dam/brands/edwards-vacuum/edwards-website-assets/knowledge-and-insights/innovation-hub/documents/Hydrogen%20Recovery%20System%20as%20Published%20Semiconductor%20Digest.pdf)
- Electrostatic clamps on both wafer stage and reticle stage have been part of the NXE design since the NXE:3100. — [Stoeldraijer et al., 2009](https://euvlsymposium.lbl.gov/pdf/2009/pres/O_ET-01_Stoeldraijer_ASML.pdf)
- ASML built a fast contactless 3/2 hydrogen valve that rides on the wafer stage: in one mode hydrogen thermally conditions the wafer to reduce heat-load drift (overlay); in the other it shortens wafer swap by 1.2 s (worth ~9 wph). 30 Hz switching, 5 ms switch with ≤1 µm position error, <30 mW dissipation, synchronised with EUV exposure. — [Donose, DSPE DPPM case, 2020](https://dspe.nl/knowledge/dppm-cases/fast-hydrogen-valve-for-wafer-stage-application)
- Cooling hood ("top cooler") for High-NA: a cold body near the wafer extracts heat through gas; cooling power is matched to exposure load and switched between scans via gas pressure. — [van Schoot et al., EUVL Workshop 2017](https://www.euvlitho.com/2017/P22.pdf)
- ASML patent detail (design intent, not a product spec): cooling elements either side of the beam in the scan direction, 20–200 µm above the wafer, hydrogen at >200 Pa (examples to ~5,000 Pa) in the gap, element held between −18 °C and 2 °C, removing ~1.5–3 W each (~3–6 W total) over a 26 x 10 mm area; ~300 W/m^2K at 1,000 Pa and 0.5 mm; aim is to stop local expansion and wafer slip over the burls. — [US10747127B2, "Lithographic apparatus", ASML Netherlands BV, priority 2 Sep 2016, granted 18 Aug 2020](https://patents.google.com/patent/US10747127)
- Pellicle status (PRESS, May 2026): the composite silicon pellicle exceeds 90% transmission at 380 W; carbon-nanotube pellicles (up to 97%) are planned for 600–1,000 W sources. — [L. James, Tom's Hardware, 1 May 2026](https://www.tomshardware.com/tech-industry/semiconductors/asml-lithograpy-roadmap-examined-from-duv-to-hyper-na)
- Earlier pellicle data (secondary): 70 nm polysilicon membrane 82% transmission; pellicle expected to reach ~686 °C at 250 W. — [Wikipedia, "Extreme ultraviolet lithography"](https://en.wikipedia.org/wiki/EUVL)
- DUV comparison: pellicle deformation creates a 0.5–1 nm scan-up/scan-down overlay fingerprint, modelled down to 0.1–0.2 nm residual; the NXT:2050i wafer table was made more wear-resistant and reticle clamping distortion was reduced. — [Raaijmakers, Bits&Chips 01/2021](https://issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779)
- PRESS (Sept 2026): a translated report of ASML's SEMICON Taiwan talk mentions a "148 mm wafer clamp design" for High-NA; meaning unclear (possibly a translation artefact). Unverified. — [TechNews, 1 Sep 2026](https://technews.tw/2026/09/01/high-na-euv-moving-towards-the-era-of-high-volume-production/)

### Inferences
- EUV energy into the wafer: 30 mJ/cm^2 x 8.58 cm^2 (26 x 33 mm) ≈ 0.26 J per field; ~96 fields ≈ 25 J per wafer; at 220 wph (16.4 s per wafer) that is ~1.5 W average from in-band EUV alone. The patent's 3–6 W cooling capacity is the same order of magnitude, consistent with the hood being sized to cancel exposure heat locally.
- The on-stage hydrogen valve implies a hydrogen backfill layer between wafer and clamp for thermal contact (the usual electrostatic-chuck practice); the DSPE case does not state this explicitly.

### Gaps
- Dynamic gas lock: no accessible primary description with numbers (only patents surfaced in search; not read). Burl count/pitch, clamp flatness, clamp voltage, wafer-table cooling water specs, reticle heating corrections, and reticle fall-on defect rates per reticle pass: not found.

## 6. Published performance per tool: overlay (DCO/MMO/OPO), CDU, throughput and dose

### Takeaway
Matched-machine overlay specs have stepped 1.5 nm (NXE:3400C) → 1.1 nm (NXE:3600D) → ≤0.9 nm (NXE:3800E) → 0.7 nm (EXE:5200B), with factory results beating spec by 0.2–0.3 nm; throughput is quoted at 30 mJ/cm^2 for NXE (160 → 220 wph) and 50 mJ/cm^2 for EXE (175 wph unstitched, ~125–135 wph in stitched/"AB" mode).

### Cited Findings
| Tool | Overlay | Throughput (dose) | Other | Type / date | Source |
|---|---|---|---|---|---|
| NXE:3100 | SMO 4.5 nm, MMO 7.0 nm | 60 wph (10 mJ/cm^2) | NA 0.25 | SPEC 2009 | [Stoeldraijer 2009](https://euvlsymposium.lbl.gov/pdf/2009/pres/O_ET-01_Stoeldraijer_ASML.pdf) |
| NXE:3400C | MMO 1.5 nm; FAT example 1.6 nm | 135 wph (145 with upgrade); 136 wph at 30 mJ/cm^2 | — | SPEC/DEMO 2020–22 | [van Schoot 2022](https://euvlitho.com/2022/P3.pdf); [Wikipedia table](https://en.wikipedia.org/wiki/EUVL) |
| NXE:3600D | MMO spec 1.1 nm; DCO 0.9 nm; EUV-to-DUV 0.82 nm vs 0.93 spec; best FAT 0.8 nm X/Y; OPO 1.7 nm | 160 wph (30 mJ/cm^2); 178–185 wph at 30 mJ/cm^2 shown at ASML; 180 wph at 20 mJ/cm^2 at customers | CDU 0.39 nm (16 nm iso) / 0.29 nm (13 nm dense) vs 0.7 spec; availability ~93% | SPEC + DEMO 2021–23 | [Mastenbroek & van Schoot 2021](https://www.euvlitho.com/2021/P3.pdf); [van Schoot 2022](https://euvlitho.com/2022/P3.pdf); [Maas 2023](https://euvlitho.com/2023/P62.pdf); [S. Jones, SemiWiki, 24 Jun 2022](https://semiwiki.com/semiconductor-services/techinsights/314387-asml-euv-update-at-spie/) |
| NXE:3800E | DCO ≤0.8 nm; MMO ≤0.9 nm; OPO 1.4 nm (m+3σ) | ≥220 wph (30 mJ/cm^2, clean collector); initial >195 wph | Full-wafer CDU ≤0.7 nm; >500 W source | SPEC 2023; shipped at full 220 wph spec in 2025 | [Maas 2023](https://euvlitho.com/2023/P62.pdf); [ASML Annual Report 2025, strategic report](https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf) |
| EXE:5000 | Spec 1.1 nm MMO (2022 roadmap); 0.6 nm matched to a low-NA tool reported at SPIE 2025 | 150 wph (2022 roadmap); 110 wph unstitched / 75 wph stitched per 2026 press table | 8 nm resolution | SPEC 2022; DEMO 2025 (secondary) | [van Schoot 2022](https://euvlitho.com/2022/P3.pdf); [Patel & Koch, SemiAnalysis, 14 Apr 2025](https://newsletter.semianalysis.com/p/spie2025); [Tom's Hardware, 1 May 2026](https://www.tomshardware.com/tech-industry/semiconductors/asml-lithograpy-roadmap-examined-from-duv-to-hyper-na) |
| EXE:5200B | 0.7 nm | 175 wph (50 mJ/cm^2); 135 wph "AB"/acceptance; 125 wph with stitching per another report | +60% productivity vs EXE:5000 | SPEC/acceptance Dec 2025; PRESS 2026 | [van Gerven, Bits&Chips, 16 Dec 2025](https://bits-chips.com/article/intel-begins-acceptance-testing-of-asmls-exe5200b-high-na-euv-scanner/); [ASML EXE:5200B page (dose)](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5200b); [ASML AR 2025](https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf); [Shilov, Tom's Hardware, 8 Sep 2026](https://www.tomshardware.com/tech-industry/semiconductors/intel-surpasses-one-million-high-na-euv-wafers-processed-outpaces-the-rest-of-the-industry-combined-company-also-trailblazing-giant-6-12-photomasks-to-speed-production-and-lower-costs1); [TrendForce, 1 Sep 2026](https://www.trendforce.com/news/2026/09/01/news-asml-advances-high-na-euv-toward-high-volume-manufacturing-as-10-systems-reportedly-go-live-at-4-customers/) |

- NXE:3800E vs NXE:3600D headline (Bits&Chips, 19 Mar 2024): >220 wph vs 160 wph at 30 mJ/cm^2; 0.9 nm vs 1.1 nm matched-machine overlay. — [van Gerven, Bits&Chips, 2024](https://bits-chips.com/article/asmls-high-na-euv-technology-is-seeping-into-low-na-tools)
- Conflict: ASML's 2025 annual report text gives 220 wph for the NXE:3800E (+37% vs 3600D) while the CEO Q&A in the same report says 230 wph; Tom's Hardware (May 2026) likewise mentions 195 wph upgradable to 230. — [ASML AR 2025](https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf); [Tom's Hardware, 1 May 2026](https://www.tomshardware.com/tech-industry/semiconductors/asml-lithograpy-roadmap-examined-from-duv-to-hyper-na)
- Conflict/drift in High-NA throughput claims: >185 wph (2017 and ASML 2024 story, with "220 wph in 2025" roadmap), 150 wph EXE:5000 / 220 wph EXE:5200B (2022 roadmap), versus 175 wph at 50 mJ/cm^2 delivered on EXE:5200B. Earlier figures did not state the 50 mJ/cm^2 dose basis. — [ASML "5 things" 2024](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv); [van Schoot 2022](https://euvlitho.com/2022/P3.pdf); [van Schoot et al. 2017](https://www.euvlitho.com/2017/P22.pdf)
- High-NA status, 2026: Intel completed acceptance of the first EXE:5200B and is shipping Intel 18A Core Ultra Series 3 (Panther Lake) product with some layers dual-qualified on High-NA, yields matched to NXE (ASML press release, 15 Jul 2026). — [ASML, "High NA EUV reaches new readiness milestone with first high-volume Logic product", 15 Jul 2026](https://investor.asml.com/news-releases/news-release-details/high-na-euv-reaches-new-readiness-milestone)
- Fleet, Sept 2026 (Greet Storms, ASML SVP High-NA product management, SEMICON Taiwan): 10 High-NA systems running at 4 customers, 3 more shipping/installing; >1.35 million wafers exposed; fleet uptime 84%, expected 90% by end-2026, target 93%. — [TechNews, 1 Sep 2026](https://technews.tw/2026/09/01/high-na-euv-moving-towards-the-era-of-high-volume-production/); [TrendForce, 1 Sep 2026](https://www.trendforce.com/news/2026/09/01/news-asml-advances-high-na-euv-toward-high-volume-manufacturing-as-10-systems-reportedly-go-live-at-4-customers/)
- Intel alone passed 1 million High-NA wafers (Sept 2026), up from ~30,000 in Feb 2025; ASML said in April 2026 the shipped fleet had run >500,000 wafers at >80% availability. — [Shilov, Tom's Hardware, 8 Sep 2026](https://www.tomshardware.com/tech-industry/semiconductors/intel-surpasses-one-million-high-na-euv-wafers-processed-outpaces-the-rest-of-the-industry-combined-company-also-trailblazing-giant-6-12-photomasks-to-speed-production-and-lower-costs1)
- ASML Annual Report 2025: four 0.55 NA systems recognised as revenue in 2025; customers ran >400,000 High-NA wafers by year-end 2025; EXE expected to support HVM in 2027. — [ASML AR 2025](https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf)
- Roadmap (PRESS, May 2026): NXE:3800F >260 wph / ≤0.9 nm (~2027); NXE:4200G >300 wph / ≤0.8 nm; EXE:5200C 190 / 160 wph, sub-0.8 nm (2027–28); EXE:5200D ≥195 / ≥175; EXE:5400E ≥210 / ≥180, sub-0.7 nm; EXE:5600 ≥250 wph. — [Tom's Hardware, 1 May 2026](https://www.tomshardware.com/tech-industry/semiconductors/asml-lithograpy-roadmap-examined-from-duv-to-hyper-na)

### Inferences
- "AA" vs "AB" throughput modes appear to mean unstitched (same half-field mask repeated) versus stitched (two different half-field masks A and B per full die); the sources retrieved do not define the terms, but the 175/135 and 190/160 pairings line up with the "with stitching" wording.
- Demonstrated-vs-spec margin is consistent: NXE:3600D FAT 0.8 nm vs 1.1 nm spec; EXE:5000 0.6 nm (reported) vs 1.1 nm spec.

### Gaps
- The JM3 2024 paper with first EXE:5000 imaging/overlay data and any SPIE 2026 EXE:5200B results were not readable; the 0.6 nm EXE:5000 figure is from a secondary write-up.
- NXE:3400C "170 wph at 20 mJ/cm^2" and focus-uniformity specs for any model: not verified.
- ASML product-page spec digits (wph, resolution) were not machine-readable; only the dose basis (30 mJ/cm^2 NXE:3800E; 50 mJ/cm^2 EXE) was confirmed there.

## 7. Thermal engineering and vacuum-system constraints

### Takeaway
Thermal control is handled by removing exposure heat at the wafer through hydrogen (clamp gas and cooling hood), mitigating mirror heating in the optics, and designing every in-vacuum actuator for milliwatt-level dissipation; the vacuum is kept "ultra clean" by per-module outgassing budgets, material selection and cleaning rules.

### Cited Findings
- "Ultra Clean Vacuum" on the NXE platform is achieved through material selection, per-module outgassing budgets and cleaning procedures; outgassing requirements were reported met (2009). — [Stoeldraijer et al., 2009](https://euvlsymposium.lbl.gov/pdf/2009/pres/O_ET-01_Stoeldraijer_ASML.pdf)
- In-vacuum actuator design example: the wafer-stage hydrogen valve dissipates <30 mW (bistable magnetic holding), uses a stationary directly water-cooled coil, a monolithic flexure, and a contactless seal with slight overpressure to keep particles out. — [Donose, DSPE DPPM case, 2020](https://dspe.nl/knowledge/dppm-cases/fast-hydrogen-valve-for-wafer-stage-application)
- NXE:3800E mitigates mirror heating to cut aberrations and adds high-power imaging control. — [ASML NXE:3800E page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-nxe-3800e); [ASML AR 2025](https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf)
- Hydrogen doubles as a heat-removal medium in the EUV tool, per Edwards. — [Bailey, Semiconductor Digest, 2023](https://www.edwardsvacuum.com/content/dam/brands/edwards-vacuum/edwards-website-assets/knowledge-and-insights/innovation-hub/documents/Hydrogen%20Recovery%20System%20as%20Published%20Semiconductor%20Digest.pdf)
- Temperature is described by ASML (DUV context) as the hardest parameter to control; reticles and wafers are pre-conditioned to target temperature before entering the scanner. — [Raaijmakers, Bits&Chips 01/2021](https://issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779)
- Energy per wafer pass has fallen 57% since the first HVM EUV shipment in 2018. — [ASML AR 2025](https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf)

### Inferences
- At ~5 Pa hydrogen there is negligible convective cooling, so every watt dissipated by stage motors or absorbed from EUV must leave by conduction to water-cooled bodies or through deliberately pressurised local gas gaps (hundreds to thousands of Pa in the cooling-hood patent versus ~5 Pa ambient).

### Gaps
- mK-level temperature-stability specs, cooling-water flow-induced vibration budgets, mirror heat loads and wafer-table cooling details: no accessible primary numbers.
- Cable slabs and how planar-motor coils are cooled/encapsulated in vacuum: not found.

## 8. Overlay error-budget structure and feed-forward/feedback

### Takeaway
ASML reports overlay at three nested levels — dedicated-chuck (DCO), matched-machine (MMO) and on-product (OPO) — and the published triples (0.9/1.1/1.7 nm for NXE:3600D; ≤0.8/≤0.9/1.4 nm for NXE:3800E) show that scanner stage/grid error is now a minority of on-product overlay.

### Cited Findings
- NXE:3600D: DCO 0.9 nm, MMO 1.1 nm, OPO 1.7 nm at 160 wph. — [Mastenbroek & van Schoot, 2021](https://www.euvlitho.com/2021/P3.pdf)
- NXE:3800E: DCO ≤0.8 nm, MMO ≤0.9 nm, OPO 1.4 nm (mean + 3σ). — [Maas, 2023](https://euvlitho.com/2023/P62.pdf)
- Contributors ASML has named in its own improvement lists: wafer-stage accuracy/stiffness/damping, wafer-table wear, reticle clamping distortion, lens distortion fingerprint, pellicle deformation, temperature conditioning, alignment mark count (DUV NXT:2050i list). — [Raaijmakers, Bits&Chips 01/2021](https://issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779)
- Feed-forward examples: pellicle-deformation model correcting 0.5–1 nm to 0.1–0.2 nm (DUV); per-wafer correction of optics and stages from in-situ measurements (NXE:3800E); cooling-hood power matched to exposure load (High-NA). — [Raaijmakers 2021](https://issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779); [ASML NXE:3800E page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-nxe-3800e); [van Schoot et al. 2017](https://www.euvlitho.com/2017/P22.pdf)
- Secondary claim: the NXE:3400 overlay budget of 1.4 nm is said to be largely consumed by non-telecentricity combined with wafer defocus. — [Wikipedia, "Extreme ultraviolet lithography" (its ref. 100)](https://en.wikipedia.org/wiki/EUVL)

### Inferences
- Root-sum-square reading (assumes independent terms; illustrative): NXE:3600D matching term ≈ sqrt(1.1^2 − 0.9^2) ≈ 0.63 nm and product/process term ≈ sqrt(1.7^2 − 1.1^2) ≈ 1.30 nm; NXE:3800E matching ≈ 0.41 nm and product/process ≈ 1.07 nm. The process-side term exceeds the scanner term in both generations.
- Scale analogies with sourced inputs: 0.9 nm overlay on a 300 mm wafer is 3 parts per billion of the wafer diameter; 60 pm sensor accuracy is ~1/15 of the 0.9 nm MMO spec; ASML's nanometre-and-nanosecond statement corresponds to a stage moving ~1 m/s (1 nm of travel per ns).

### Gaps
- A term-by-term ASML overlay budget (stage, alignment, lens, reticle, wafer heating, matching) for any EUV model was not found in accessible sources.

## 9. Machine facts and suppliers

### Takeaway
A low-NA NXE ships as ~40 containers on three 747 freighters and weighs roughly 150–200 t depending on the source; the EXE weighs ~150 t, shipped in 250 crates for the first unit and needed 250 engineers and six months to install, at about EUR 350M versus ~EUR 170M for low-NA (2024 prices).

### Cited Findings
- NXE (Intel description): 100,000 parts, nearly 200 tons, shipped in 40 freight containers on 3 cargo 747s and 20 trucks; about the size of a school bus. — [Intel Newsroom, "EUV: The Most Precise, Complex Machine at Intel"](https://www.intel.com/content/www/us/en/newsroom/news/euv-most-precise-complex-machine.html)
- Reuters (Jan 2026): about 150 tons, school-bus size, ~40 containers flown on 747s, about USD 250M per machine; ASML shipped 44 EUV systems in 2025. Conflicts with Intel's "nearly 200 tons". — [T. Sterling, Reuters, 27–28 Jan 2026 (via Yahoo Finance)](https://finance.yahoo.com/news/explainer-250-million-asml-printer-050227041.html)
- EXE:5000: 150,000 kg; EUR 350M (USD 380M); low-NA EUV EUR 170M; first system took 250 crates, 250 engineers and six months (ASML spokesperson, Feb 2024). — [Bloomberg via Data Center Knowledge, 13 Feb 2024](https://www.datacenterknowledge.com/ai-data-centers/asml-shows-off-380m-165-ton-machine-behind-ai-shift)
- Tom's Hardware (4 Mar 2024) repeats ~330,000 lb, 250 crates, 250 ASML+Intel engineers, ~6 months, ~USD 380M, and puts a low-NA NXE at ~USD 183M. — [A. Shilov, Tom's Hardware, 4 Mar 2024](https://www.tomshardware.com/tech-industry/semiconductors/intel-shares-biggest-unboxing-video-ever-as-asmls-dollar380-million-high-na-lithography-machine-is-installed-in-oregon-fab)
- EXE systems are built from modules tested independently before integration; first modules shipped to Intel in December 2023. — [ASML "5 things" 2024](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv)
- Suppliers: ZEISS SMT (projection optics, co-developed EXE:5200B optics); Trumpf (drive laser); VDL (wafer handler, wafer stage parts), Kyocera (wafer stage ceramics), Berliner Glas (wafer table), ASML Wilton (reticle stage). — [ASML EXE:5200B page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5200b); [Reuters, Jan 2026](https://finance.yahoo.com/news/explainer-250-million-asml-printer-050227041.html); [Raaijmakers, Bits&Chips 01/2021](https://issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779)
- VDL ETG took full product responsibility for ASML's wafer handler around 2012; Bits&Chips reported on 13 Oct 2026 that the arrangement failed after more than a decade and ASML took back full control (details paywalled). — [R. Raaijmakers, Bits&Chips, 13 Oct 2026](https://bits-chips.com/article/outsourcing-wafer-handler-to-vdl-etg-fails-asml-takes-back-full-control/)
- ASML works with over 5,000 suppliers and holds a 24.9% stake in Zeiss's semiconductor optics business (as reported). — [N. Hacker, "The world's most complex machine", Works in Progress, 23 Apr 2026](https://worksinprogress.co/issue/the-worlds-most-complex-machine/)

### Inferences
- Mass figures for NXE range from ~150 t (Reuters 2026) to "nearly 200 tons" (Intel); the commonly quoted ~180 t sits inside that range but was not seen in a primary source this session.

### Gaps
- "Seven 747s" for EXE, EUR 180–220M NXE:3800E pricing, and Prodrive's role (motion amplifiers/electronics): not verified.
- No module count or parts count specific to EXE was found.

### Source key (full identities)
- ASML, "5 things you should know about High NA EUV lithography", ASML news story, 2024 — https://www.asml.com/en/news/stories/2024/5-things-high-na-euv
- ASML, "Mechanics & mechatronics", technology page (accessed Dec 2026) — https://www.asml.com/en/technology/lithography-principles/mechanics-and-mechatronics
- ASML product pages: TWINSCAN NXE:3800E, EXE:5000, EXE:5200B (accessed Dec 2026)
- ASML Annual Report 2025, Strategic report section (published early 2026) — https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf
- ASML press release, "High NA EUV reaches new readiness milestone with first high-volume Logic product", 15 Jul 2026 — https://investor.asml.com/news-releases/news-release-details/high-na-euv-reaches-new-readiness-milestone
- J. van Schoot, "This Machine Could Keep Moore's Law on Track", IEEE Spectrum, 29 Jul 2023 — https://spectrum.ieee.org/high-na-euv
- J. van Schoot, K. Troost, A. Pirati, R. van Ballegoij, P. Krabbendam, J. Stoeldraijer, E. Loopstra, J. Benschop, J. Finders, H. Meiling, E. van Setten (ASML); B. Kneer, B. Thuering, W. Kaiser, T. Heil, S. Migura, J. T. Neumann (Zeiss), "High-NA EUV lithography enabling Moore's law in the next decade", EUVL Workshop, Berkeley, 15 Jun 2017 — https://www.euvlitho.com/2017/P22.pdf
- M. Mastenbroek, J. van Schoot, "High-NA EUV Progress and Outlook", EUVL Workshop, 8 Jun 2021 — https://www.euvlitho.com/2021/P3.pdf
- J. van Schoot, "High NA EUV: Getting closer to introduction", EUVL Workshop, 7 Jun 2022 — https://euvlitho.com/2022/P3.pdf
- R. Maas (slides credited to M. Lercel, C. Smeets, S. Young), "EUV Industrialization", EUVL Conference 2023 — https://euvlitho.com/2023/P62.pdf
- J. Stoeldraijer, D. Ockwell, C. Wagner, "EUVL into production – Update on ASML's NXE platform", International EUVL Symposium, Prague, 2009 — https://euvlsymposium.lbl.gov/pdf/2009/pres/O_ET-01_Stoeldraijer_ASML.pdf
- M. van de Kerkhof, A. M. Yakunin, D. Astakhov, M. van Kampen, R. van der Horst, V. Banine, "EUV-induced hydrogen plasma: pulsed mode operation and confinement in scanner", J. Micro/Nanopattern. Mater. Metrol. 20(3) 033801 (2021); arXiv:2105.10029
- M. van de Kerkhof et al., "Miniature Plasma Source for In-Situ Scanner Cleaning", arXiv:2106.09944 (2021)
- R. Donose (ASML), "Fast contactless hydrogen valve for wafer stage application", DSPE DPPM case, 2020 — https://dspe.nl/knowledge/dppm-cases/fast-hydrogen-valve-for-wafer-stage-application
- DSPE, "Event report – DSPE Precision-in-Business day at ASML", 29 Mar 2018
- US10747127B2, "Lithographic apparatus", ASML Netherlands BV (priority 2 Sep 2016; granted 18 Aug 2020)
- C. Bailey (Edwards), "Hydrogen Recovery in EUV Lithography", Semiconductor Digest, Apr/May 2023
- S. D. Hsu, J. Liu, "Challenges of anamorphic high-NA lithography and mask making", Adv. Opt. Techn. 6(3-4), 293–310 (2017), DOI 10.1515/aot-2017-0024
- C. P. Bosman Barros, H. Butler, J. van de Wijdeven, R. Tóth, "On feedforward control of piezoelectric dual-stage actuator systems" (TU/e, ASML) — https://core.ac.uk/download/492634444.pdf
- Bits&Chips: P. van Gerven, 19 Mar 2024 and 16 Dec 2025; R. Raaijmakers, 01/2021 issue and 13 Oct 2026
- Tom's Hardware: A. Shilov, 4 Mar 2024 and 8 Sep 2026; L. James, 1 May 2026
- TrendForce, 1 Sep 2026; TechNews (Taiwan), 1 Sep 2026 (SEMICON Taiwan talk by Greet Storms, ASML)
- Bloomberg News via Data Center Knowledge, 13 Feb 2024; T. Sterling, Reuters, Jan 2026; Intel Newsroom (undated)
- S. Jones, "ASML EUV Update at SPIE", SemiWiki, 24 Jun 2022; D. Patel, J. Koch, SemiAnalysis, 14 Apr 2025
- Not readable this session (bot wall): J. van Schoot et al., "Next step in Moore's law: high NA EUV system overview and first imaging and overlay performance", JM3 24(1) 011009, 6 Dec 2024, DOI 10.1117/1.JMM.24.1.011009; J. van Schoot et al., "High-numerical aperture extreme ultraviolet scanner for 8-nm lithography and beyond", JM3 16(4) 041010, 30 Oct 2017, DOI 10.1117/1.JMM.16.4.041010

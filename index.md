An Open Dossier · **EUV-001**

# How ASML’s EUV Scanner Earns Its Nanometre

*Irfan Ali-Khan — Independent Researcher*

**Chapter 1 — the anatomy of a specification. Working draft, produced by an AI system and not yet reviewed by the author.** ASML specifies that its extreme-ultraviolet scanners print features 13 nm and 8 nm wide and stack each layer of a chip on the last to within a nanometre, at more than two hundred wafers an hour. This dossier asks how. It walks the machine subsystem by subsystem — the tin plasma, the mirrors, the stages, the mask and the resist — and then tests one unifying conjecture: that the precision is steered rather than built, produced while the machine runs by nested loops that measure an error and cancel it. Physics confirmed by independent laboratories is asserted plainly. Numbers that come only from ASML, Zeiss or the press that relays them are attributed and marked REPORTED. The conjecture itself is marked OPEN-UNVERIFIED, because the papers that hold its quantitative core could not be opened. Where sources ran out, a late section asks instead whether the unverified numbers are the size that physics allows, and another begins to work out what each part of such a machine must achieve. The arithmetic on this page is declared once and recomputed by a script each time the page changes; the script checks the sums, not the inputs. **Don't trust this paper — run it.**

## Avenues

| Avenue | Thesis | Status | Forecast | Sources |
|---|---|---|---|---|
| Why tin, and why a long-wavelength laser | Tin ions Sn8+ to Sn14+ pile their emission into the 2% band at 13.5 nm, and a 10.6 µm drive laser keeps the plasma thin enough to let that light out. Independent, peer-reviewed plasma physics. (The efficiency history, about 1% to about 6% after a flattening pre-pulse was added, is the source builders’ own account.) | ESTABLISHED | — | versolato2019, torretti2020, hemminga2022 |
| Mirrors that cap near 70% per bounce | A molybdenum/silicon stack with a 6.9 nm period reflects 68–70% at 13.5 nm in two independent laboratories’ measurements. About a dozen such reflections (this dossier’s count) pass about 1% of the light. No coating in the open literature does materially better. | ESTABLISHED | — | bajt2001, yulin2016 |
| The lopsided optics follow from geometry | A mirror mask lit at 6° cannot accept a light cone wider than 6°. At NA 0.55 and 4× reduction the cone half-angle is 7.9°; at 8× it is 3.9°. So High-NA demagnifies 8× in the scan direction, and the field halves. The geometry is arithmetic, recomputed by this page’s checks; the tilt angles and the choice of 8× are the designers’ own disclosures. | ESTABLISHED | — | heil2015, hsu2017, zeiss2024 |
| A few absorbed photons per nm² at the reference dose | At 30 mJ/cm² only 20.4 photons land on each square nanometre and a 30 nm organic resist absorbs about 2.8 of them (arithmetic on measured absorption). In a Fractilia/Intel measurement on an EUV-plus-pitch-halving process at 21 nm pitch, local variation (2.09 nm, three-sigma) was six times the wafer-level variation (0.33 nm). | ESTABLISHED | — | fallica2017, mack2024, leray2019 |
| The headline specifications | NXE:3800E: 0.33 NA, 13 nm, at least 220 wafers/hour at 30 mJ/cm², matched-machine overlay at most 0.9 nm. EXE:5200B: 0.55 NA, 8 nm, 175 wafers/hour at 50 mJ/cm² rated (135 at customer acceptance), 0.7 nm overlay. All from ASML's own documents or trade press relaying ASML; no independent measurement is public. | REPORTED | — | maas2023, ar2025, vangerven2025, technews2026 |
| Picometre mirrors, 60 pm sensors, 8 g and 32 g stages | Zeiss reports mirror figure near 50 pm rms against interferometers repeatable to about 10 pm; ASML reports stage position sampled about 20,000 times a second by sensors good to about 60 pm, and High-NA stages accelerating at 8 g (wafer) and 32 g (reticle). Vendor slide decks and web pages; not independently reproduced. | REPORTED | — | zeiss2018, zeiss2021, asmlmech, asml5things |
| A 1,000 W source has been demonstrated | ASML's 2025 annual report dates a first 1,000 W EUV source demonstration to April 2025; every technical detail (about 100 kHz, three laser pulses per droplet) comes from press relays of one Reuters interview. Whether the power was dose-controlled or sustained is not stated anywhere this dossier could read. | REPORTED | — | ar2025, vangerven2026, shilov2026 |
| The steering conjecture | This dossier’s central conjecture: ASML’s precision in overlay, dose and focus is steered rather than built — stable hardware wrapped in nested measure-and-correct loops, each removing an error at least ten times the specification. Two ratios are now sourced, both from ASML (wafer placement, about 90,000; wafer heating, cut about tenfold and then about sixfold by two loops). They are reduction factors from the maker, not a full error budget, and the ordinary alternative is not excluded. Ledger claim T1. | OPEN-UNVERIFIED | — | vandenbrink2016, muller2003, zeiss2018, asmlmech, heertjes2020 |
| Two numbers that do not fit comfortably | First-principles arithmetic flags two open tensions. At the efficiencies ASML published in 2019, a 600 W source is expected to need about 52 kW of laser light on the droplets, against the 40 kW TRUMPF describes; and a High-NA machine appears to deliver about the same share of its lamp’s light as the six-mirror design, which sits badly with the eight mirrors often quoted. Each hinges on a fact not in hand. Ledger claims K7 and K8. | OPEN-UNVERIFIED | — | fomenkov2019, trumpf, ar2025 |
| A first requirements tree | We conjecture that ASML’s real error budget is of the scale this dossier derives from the published specifications: ten equal shares of 0.28 nm, hence 1.1 nm at the mask table, 11 nm of mask height, a tenth of a billionth of a radian in mirror aim, and a cut in field heating first put at 56-fold and now, by simulation, at 11- to 20-fold. Five vendor figures agree in scale; the tree has five free choices, so that is weak evidence. It is a reference design, level one of five, not ASML’s budget. Ledger claims B0–B9. | OPEN-UNVERIFIED | — | heertjes2020, vanschoot2017, zeiss2022, baer2018 |
| A small-field scanner | We conjecture that the simplest machine reaching ASML’s result, though not its speed, is a two-mirror small-field optic with scanning tables: about one wafer an hour, a 22 W laser in place of 21.5 kW, almost no heat correction, tables at 0.3 g. A Berkeley research tool shows two mirrors can print 8 nm with a 0.21 nm wavefront over a tiny field. Untested: the field size, the stripe seams, hour-long drift. Ledger claims C0–C4. | OPEN-UNVERIFIED | — | anderson2019, naulleau2015 |
| Challengers to the tin-plasma scanner | A Chinese prototype that generates EUV light but has made no working chips; free-electron-laser sources funded in the US and Japan with first prototypes dated 2028–2030; an X-ray startup claiming overlay under 1.6 nm. All known through company claims or press summaries. None has had an overlay, dose-stability or availability figure for a complete machine confirmed by anyone but itself. | REPORTED | — | techrepublic2025, trendforce2026, nist2026, kek2025, substrate2025 |
| F1 (proposed) — High-NA becomes a production tool | By 2027-12-31, ASML states a fleet-average availability of at least 90% for its EXE systems. It stood at 84% in July 2026 against ASML’s own forecast of 90% for the end of 2026. Drafted by AI; not yet adopted by the author. | FORECAST | ~65% by 2027-12-31 | technews2026, vangerven2026b |
| F2 (proposed) — a second chipmaker ships on High-NA | By 2028-12-31, a chipmaker other than Intel, or ASML naming that chipmaker, announces volume shipments of a product with at least one High-NA-exposed layer. Drafted by AI; not yet adopted by the author. | FORECAST | ~55% by 2028-12-31 | asml2026jul, tsmc2026 |
| F3 (proposed) — the kilowatt source reaches a customer | By 2031-12-31, ASML states that it has shipped to a customer a scanner whose source is rated at 1,000 W or more at intermediate focus. Drafted by AI; not yet adopted by the author. | FORECAST | ~30% by 2031-12-31 | vangerven2026, shilov2026 |
| F4 (proposed) — nanotube pellicles enter production | By 2028-12-31, a chipmaker, ASML or a pellicle supplier names a customer using carbon-nanotube pellicles in volume production. Drafted by AI; not yet adopted by the author. | FORECAST | ~50% by 2028-12-31 | mitsui2024, lapedus2021 |
| F5 (proposed) — ASML stays alone in EUV to 2030 | On 2030-12-31, no organisation other than ASML has a 13.5 nm scanner in volume chip production, and none has one whose overlay of 2 nm or better has been reported by a party other than its maker. Resolves by a documented search on that date. Drafted by AI; not yet adopted by the author. | FORECAST | ~80% by 2030-12-31 | techrepublic2025, trendforce2026 |

## Consistency checks

Results from `verification/verify_numbers.py` — the same checks the in-page console runs; CI reruns them on every commit.

- [PASS] Consistency: at least one avenue in the landscape
- [PASS] Consistency: every FORECAST has a dated signpost
- [PASS] Consistency: all forecast probabilities lie in [0,100]
- [PASS] Photon: one 13.5 nm photon carries 91.8 eV (hc/λ)
- [PASS] Photon: that is 14.3 times a 193 nm deep-UV photon
- [PASS] Photon: 13.5 nm is about forty times shorter than green light at 550 nm
- [PASS] Photon: 30 mJ/cm² delivers 20.4 photons per nm²
- [PASS] Photon: a 30 nm organic resist (α = 5 per µm) absorbs 13.9% of them
- [PASS] Photon: so about 2.8 photons are absorbed per nm² at 30 mJ/cm²
- [PASS] Edge: an edge segment 13 nm long and 5 nm deep at half brightness absorbs about 92 photons
- [PASS] Edge: counting noise on 92 photons moves that edge about 0.7 nm (one sigma) at NILS 2
- [PASS] Edge: that is about 2 nm at three sigma
- [PASS] Edge: which is more than twice the 0.9 nm overlay target
- [PASS] Edge: measured local variation was 6.3 times the wafer-level (2.09 nm / 0.33 nm)
- [PASS] Resolution: 13 nm at NA 0.33 is Rayleigh k1 = 0.32
- [PASS] Resolution: 8 nm at NA 0.55 is Rayleigh k1 = 0.33
- [PASS] Resolution: depth of focus λ/NA² is 124 nm at NA 0.33
- [PASS] Resolution: and 45 nm at NA 0.55
- [PASS] Resolution: 5 nm at NA 0.75 would need k1 = 0.28
- [PASS] Resolution: with only 24 nm depth of focus
- [PASS] Mask: cone half-angle at NA 0.33, 4× is 4.7° (inside a 6° chief ray)
- [PASS] Mask: at NA 0.55, 4× it is 7.9° (the cones would overlap)
- [PASS] Mask: at NA 0.55, 8× it is 3.9° (inside the 5.355° adopted)
- [PASS] Mask: a 6° chief ray at 4× allows at most NA 0.42
- [PASS] Mask: 8× on a 132 mm mask leaves a 16.5 mm field
- [PASS] Source: a 27 µm droplet is a third the width of an 80 µm hair
- [PASS] Source: 21.5 kW is the power of ten 2.2 kW kettles
- [PASS] Source: a plasma at 20 eV is forty times hotter than the Sun’s 5,800 K surface
- [PASS] Source: and at 40 eV, eighty times
- [PASS] Source: 21.5 kW at 50 kHz is 0.43 J per main pulse
- [PASS] Source: 250 W at 50 kHz is 5 mJ of EUV per pulse at intermediate focus
- [PASS] Source: 6.0% of 21.5 kW is 1.29 kW of in-band EUV emitted
- [PASS] Source: 250 W of that 1.29 kW arrives, so about four fifths is lost on the way
- [PASS] Source: 250 W out of 21.5 kW is 1.2% laser-to-intermediate-focus
- [PASS] Source: the published chain multiplies out to 284 W (5 sr collected)
- [PASS] Source: or 312 W (5.5 sr collected), not 250 W
- [PASS] Source: so 12% of the chain is unaccounted for at 5 sr
- [PASS] Source: and 20% at 5.5 sr
- [PASS] Source: a 27 µm droplet at 50 kHz, fired around the clock, is about 310 g of tin a day
- [PASS] Source: ±5 µm at 75 m/s is a ±67 ns timing window
- [PASS] Source: one gigapulse at 50 kHz is 5.6 hours of firing
- [PASS] Source: a 3% duty cycle leaves the source idle 97% of the time
- [PASS] Source: 250 W from an estimated 1.17 MW is 0.021% from the wall
- [PASS] Source: a free-electron laser targeting 10 kW from 5 MW would be 0.2%
- [PASS] Source: about ten times the 250 W tin-plasma estimate
- [PASS] Source: and about four times the 600 W one
- [PASS] Optics: eleven reflections at 67% pass 1.2% of the light
- [PASS] Optics: eleven reflections at 70% pass 2.0%
- [PASS] Optics: with an 85% membrane and a 90.6% pellicle crossed twice, 0.85%
- [PASS] Optics: to 1.4%
- [PASS] Optics: NXE:3800E delivers about 1.5 W to the wafer (30 mJ/cm², 96 full fields, 220 wafers/hour)
- [PASS] Optics: that is 0.30% of a 500 W source
- [PASS] Optics: 0.2% of a 6.9 nm period is 14 pm
- [PASS] Optics: a 50 pm figure is 2.5 times the 20 pm metrology reproducibility
- [PASS] Optics: and 5 times the 10 pm repeatability
- [PASS] Optics: 50 pm figure on six mirrors gives 0.24 nm of wavefront error (2σ√6)
- [PASS] Optics: 100 pm roughness scatters 0.87% per mirror ((4πσ/λ)²)
- [PASS] Optics: six such mirrors scatter about 5%
- [PASS] Optics: 50 pm on a 0.4 m mirror (assumed size) scales to 106 µm across 850 km
- [PASS] Optics: a 90% pellicle crossed twice keeps 81%
- [PASS] Optics: so it costs 19% of the light
- [PASS] Motion: 0 to 100 km/h in 0.09 s is 31.5 g
- [PASS] Motion: 220 wafers an hour is one wafer every 16.4 s
- [PASS] Motion: EXE:5200B has at most 0.11 s per half-field (175 wafers/hour, 188 fields)
- [PASS] Motion: silicon (2.6 parts per million per kelvin) warmed by 0.001 K grows 0.8 nm over 300 mm
- [PASS] Motion: 5 Pa is a twenty-thousandth of ordinary air pressure
- [PASS] Motion: 80 µm down to 0.9 nm is a factor of about ninety thousand
- [PASS] Overlay: 0.9 nm across a 300 mm wafer is 3 parts per billion
- [PASS] Overlay: 3 parts per billion of the 3,940 km from Los Angeles to New York is 12 mm
- [PASS] Overlay: if errors add as squares, the machine’s 0.9 nm is 41% of 1.4 nm
- [PASS] Overlay: and the process adds √(1.4² − 0.9²) = 1.07 nm
- [PASS] Overlay: if errors add directly, the machine’s 0.9 nm is 64% of 1.4 nm
- [PASS] Overlay: 0.9 nm is 67 times tighter than the 60 nm budget of about 1999
- [PASS] Overlay: a 60 pm sensor is 7% of a 0.9 nm target
- [PASS] Overlay: 0.9 nm is fifteen times a 60 pm sensor
- [PASS] Light statistics: thinning to 13.9% restores at least 86% of the counting noise
- [PASS] Light statistics: so perfect light could cut the fluctuation by about 7%
- [PASS] Light statistics: a thermal emitter at 20 eV puts 1% of a photon in each mode at 91.84 eV
- [PASS] Light statistics: and 11% at 40 eV
- [PASS] Light statistics: the 2% band stays in step for 2.25 fs
- [PASS] Light statistics: about 1.4×10¹⁵ photons are collected per pulse (in units of 10¹⁵)
- [PASS] Light statistics: a 0.5 mm source into 5 sr has about ten billion directions (in billions)
- [PASS] Light statistics: mode counting gives 3% of a photon per mode for a 10 ns flash
- [PASS] Light statistics: and 0.3% for a 100 ns flash
- [PASS] Reality check: 40 pm on six mirrors gives 0.20 nm of wavefront error
- [PASS] Reality check: 20 pm on six mirrors gives 0.10 nm
- [PASS] Reality check: and 0.11 nm on eight
- [PASS] Reality check: 0.2 nm is one sixty-eighth of the 13.5 nm wavelength
- [PASS] Reality check: which leaves the image 99% as sharp as a perfect one
- [PASS] Reality check: 5,000 pulses at 50,000 a second last a tenth of a second
- [PASS] Reality check: 33 mm in that time is 0.33 m/s at the wafer
- [PASS] Reality check: a mask at 1.2 m/s, reduced four times, is 0.3 m/s at the wafer
- [PASS] Reality check: a 1.5 mm slit at 0.3 m/s lights each point for 5 ms
- [PASS] Reality check: a 2 mm slit for 7 ms
- [PASS] Reality check: 5 ms at 50,000 pulses a second is 250 pulses
- [PASS] Reality check: and 6.7 ms is 330
- [PASS] Reality check: 250 pulses average flicker down sixteen-fold
- [PASS] Reality check: and 330 pulses eighteen-fold
- [PASS] Reality check: so 0.5% at three sigma allows about 3% per pulse (1.5 mm slit)
- [PASS] Reality check: or 3.0% per pulse (2 mm slit)
- [PASS] Reality check: 170 wafers an hour is one every 21.2 s
- [PASS] Reality check: and 135 is one every 26.7 s
- [PASS] Reality check: so 10 mJ/cm² more costs 5.5 s a wafer
- [PASS] Reality check: if that is all exposure, the wafer is lit for 11 s at 20 mJ/cm²
- [PASS] Reality check: and for 16.5 s at 30 mJ/cm²
- [PASS] Reality check: 96 fields of 33 mm in 11 s is 0.29 m/s
- [PASS] Reality check: and in 16.5 s, 0.19 m/s
- [PASS] Reality check: 10 mJ/cm² more on 96 fields is 8.2 J
- [PASS] Reality check: delivered in 5.5 s, that is 1.5 W at the wafer
- [PASS] Reality check: which is 0.60% of a 250 W source
- [PASS] Reality check: 5,000 pulses of 5 mJ at 0.60% put 0.15 J on a field
- [PASS] Reality check: and 20 mJ/cm² on an 8.58 cm² field needs 0.17 J
- [PASS] Reality check: the mirror count’s 0.85% is 1.4 times that 0.60%
- [PASS] Reality check: and its 1.4% is 2.3 times
- [PASS] Reality check: at 30 mJ/cm² the light is on about six tenths of the time
- [PASS] Reality check: the 2019 machine delivers 0.37% averaged over time
- [PASS] Reality check: so idle time is a factor of 1.6
- [PASS] Reality check: source power is quoted in a 2% band, 0.27 nm wide
- [PASS] Reality check: after a 1.26-fold colour over-count, 1.4 leaves 1.1 unexplained
- [PASS] Reality check: and after 1.23-fold, 2.3 leaves 1.9
- [PASS] Reality check: fine roughness of 0.07 nm costs 0.4% a mirror
- [PASS] Reality check: and 0.15 nm costs 2%
- [PASS] Reality check: over eleven mirrors, 1.05-fold
- [PASS] Reality check: or 1.24-fold
- [PASS] Reality check: 0.60% of 500 W is 3.0 W
- [PASS] Reality check: which exposes a wafer at 30 mJ/cm² in about 8 s
- [PASS] Reality check: at about 0.4 m/s
- [PASS] Reality check: twice the 2019 machine’s 0.19 m/s
- [PASS] Reality check: a 32 g mask table at 8× allows the wafer 4 g along the scan
- [PASS] Reality check: a 26 mm step at 8 g takes 36 ms
- [PASS] Reality check: a wafer at 0.3 m/s means a mask at 2.4 m/s
- [PASS] Reality check: which reverses at 32 g in 15 ms
- [PASS] Reality check: a red laser (632.8 nm) going out and back twice repeats every 158 nm
- [PASS] Reality check: 60 pm is one part in 2,600 of that
- [PASS] Reality check: one part in 10⁸ of air density over 0.3 m shifts the reading 3 nm
- [PASS] Reality check: a 300 mm silicon wafer weighs 128 g
- [PASS] Reality check: and takes 90 J to warm by one degree
- [PASS] Reality check: one wafer’s exposure deposits 25 J
- [PASS] Reality check: enough to warm it 0.27 K if no heat left
- [PASS] Reality check: and to grow a free wafer by about 210 nm
- [PASS] Reality check: some 240 times the 0.9 nm overlay target
- [PASS] Reality check: of 500 W, 84 W reach the first projection mirror (five 70% reflections)
- [PASS] Reality check: and it absorbs about 25 W
- [PASS] Reality check: 0.1 m of glass at 30 parts per billion per degree moves 3 nm per degree
- [PASS] Reality check: sixty times a 50 pm shape error
- [PASS] Reality check: tenfold from cooling and sixfold from the model is a factor of sixty
- [PASS] Tension: in 2019, 19% of the plasma’s in-band light reached the doorway
- [PASS] Tension: at 2019 efficiencies 600 W needs about 52 kW on the droplets
- [PASS] Tension: 25% collection at 6% conversion would bring that to 40 kW
- [PASS] Tension: 1,000 W at 2019 efficiencies needs about 86 kW
- [PASS] Tension: or 42 kW at 8% conversion and 30% collection
- [PASS] Tension: 2,000 W at 9% and 35% still needs more than 60 kW
- [PASS] Tension: EXE:5200B at 175 wafers/hour, 50 mJ/cm², 188 half-fields delivers 2.0 W
- [PASS] Tension: 0.33% of an assumed 600 W source
- [PASS] Tension: and 0.25% at 135 wafers/hour
- [PASS] Tension: two more mirrors at 70% would pass only 49% of the light
- [PASS] Blueprint: ten equal shares of 0.9 nm, added as squares, are 0.28 nm each
- [PASS] Blueprint: a mask four times larger gives the mask table 1.1 nm
- [PASS] Blueprint: a 20 kg table under a 300 Hz loop is held like a 71 N/µm spring
- [PASS] Blueprint: 0.02 N moves it one 0.28 nm share
- [PASS] Blueprint: which is the weight of two grams
- [PASS] Blueprint: 0.02 N against the simulated 22 N/µm is 0.9 nm
- [PASS] Blueprint: 170 wafers an hour gives each of 96 fields 221 ms
- [PASS] Blueprint: 33 mm plus a 2 mm slit at 0.3 m/s takes 117 ms
- [PASS] Blueprint: two ramps to 0.3 m/s at 15 m/s² with 3,000 m/s³ of jerk take 50 ms
- [PASS] Blueprint: leaving 54 ms to settle
- [PASS] Blueprint: 3.1 µm/s of floor vibration at 10 Hz is 49 nm
- [PASS] Blueprint: a 0.5 Hz mount passes one four-hundredth at 10 Hz
- [PASS] Blueprint: leaving 0.12 nm
- [PASS] Blueprint: 0.28 nm over half a metre is six parts in ten billion
- [PASS] Blueprint: at 20 billionths per degree that is 28 thousandths of a degree
- [PASS] Blueprint: and for aluminium (23 millionths per degree), 25 millionths of a degree
- [PASS] Blueprint: at 6° and 4× the image moves 2.6% of a mask height error
- [PASS] Blueprint: so a 0.28 nm share allows 11 nm of mask height
- [PASS] Blueprint: at 5.355° and 8× the High-NA figure is 1.2%
- [PASS] Blueprint: allowing 19 nm for a 0.7 nm target
- [PASS] Blueprint: six traced tilt sensitivities (0.25–0.97 nm per nrad) combine to 1.35
- [PASS] Blueprint: so each mirror may tilt 0.21 billionths of a radian
- [PASS] Blueprint: six traced sideways sensitivities combine to 2.03 nm per nm
- [PASS] Blueprint: so each mirror may shift 0.14 nm
- [PASS] Blueprint: the traced 0.39 nm is 0.029 of the 13.4 nm design wavelength
- [PASS] Blueprint: and the traced 0.16 nm is 0.012
- [PASS] Blueprint: opened to NA 0.33 the traced design’s 0.92 nm is 0.069 of the wavelength
- [PASS] Blueprint: six traced curvature sensitivities (up to 0.13 nm per part in a billion) combine to 0.15
- [PASS] Blueprint: so each mirror must hold its shape to about 2 parts in a billion
- [PASS] Blueprint: a 42.7 mm golf ball at 390,000 km is 0.11 billionths of a radian
- [PASS] Blueprint: 30 mJ/cm² warms 775 µm of silicon by 0.24 K
- [PASS] Blueprint: heat crosses that thickness in about 7 ms
- [PASS] Blueprint: a free 26 mm field would grow 16 nm
- [PASS] Blueprint: 56 times its 0.28 nm share
- [PASS] Blueprint: at 1,000 W/m²K the clamp cools the wafer over 1.3 s
- [PASS] Blueprint: and at 300 W/m²K over about 4 s
- [PASS] Blueprint: in a 0.117 s exposure the clamp removes 9% of the heat at best
- [PASS] Blueprint: and 3% at worst
- [PASS] Blueprint: heat travels 6 mm sideways in silicon in 0.117 s
- [PASS] Blueprint: hydrogen (0.18 W/m·K) across a 0.1 mm gap conducts 1,800 W/m²K
- [PASS] Blueprint: two 10 mm plates at 0.3 m/s cover each point for 67 ms
- [PASS] Blueprint: plates 2.5 K colder then remove the whole 30 mJ/cm² dose
- [PASS] Blueprint: a blur of 3.9% of the pitch costs 3% of the contrast
- [PASS] Blueprint: that is 1.0 nm at a 26 nm pitch
- [PASS] Blueprint: and 0.62 nm at a 16 nm pitch
- [PASS] Blueprint: a quarter of 124 nm among six is about 13 nm each
- [PASS] Blueprint: and under 5 nm each for High-NA
- [PASS] Blueprint: one pulse in 250 is 0.4% of the dose
- [PASS] Blueprint: and one in 330 is 0.3%
- [PASS] Blueprint: 0.1 K from the zero point at 1.6 billionths per degree squared, over 1 K and 0.1 m, is 16 pm
- [PASS] Small-field: 96 fields in stripes 0.2 mm wide are 412 m of stripe
- [PASS] Small-field: at 0.1 m/s that takes 69 minutes
- [PASS] Small-field: a 300 mm wafer needs 1,500 turnarounds
- [PASS] Small-field: each 68 ms at 0.3 g
- [PASS] Small-field: together, 0.85 wafers an hour
- [PASS] Small-field: a 0.6 mm field at 0.3 m/s and 1 g gives about 7
- [PASS] Small-field: 220 wafers an hour is 258 times the slow setting
- [PASS] Small-field: and 30 times the fast one
- [PASS] Small-field: 30 mJ/cm² on a 0.2 mm stripe at 0.1 m/s is 6 mW
- [PASS] Small-field: 500 times less than 3.0 W
- [PASS] Small-field: five reflections at 70% pass 17%
- [PASS] Small-field: or 7.3% with the 2.3-fold shortfall of section 08
- [PASS] Small-field: so 82 mW at the doorway is enough
- [PASS] Small-field: 6,000 times less than 500 W
- [PASS] Small-field: at 19% collection and 2% conversion that is a 22 W laser
- [PASS] Small-field: a thousandth of 21.5 kW
- [PASS] Small-field: a 0.2 × 0.5 mm field at NA 0.33 accepts 5 sr from a plasma under 93 µm
- [PASS] Small-field: a 0.5 mm slit passes in 5 ms at 0.1 m/s
- [PASS] Small-field: 250 pulses in 5 ms need 50,000 pulses a second
- [PASS] Small-field: the first projection mirror absorbs 8 mW
- [PASS] Small-field: 3,000 times less than 25 W
- [PASS] Small-field: heat spreads 1.3 mm in silicon in 5 ms
- [PASS] Small-field: local warming is 0.018 K
- [PASS] Small-field: 13 times less than 0.24 K
- [PASS] Small-field: a distortion of about 0.12 nm, inside a 0.28 nm share
- [PASS] Small-field: tables at 0.3 g instead of 8 g, 27 times gentler
- [PASS] Small-field: 0.28 nm at the edge of a 0.2 mm field is 2.8 parts in a million
- [PASS] Small-field: at the edge of a 26 mm field it is 0.02
- [PASS] Small-field: 130 times looser
- [PASS] Small-field: two mirrors may each be 71 pm wrong for 0.2 nm
- [PASS] Small-field: six may each be 41 pm
- [PASS] Small-field: 130 stripe seams cross a 26 mm chip
- [PASS] First rung: 17 nm at NA 0.25 is a k1 of 0.32
- [PASS] First rung: a 27 µm tin droplet weighs 72 billionths of a gram
- [PASS] First rung: about 3.7 × 10¹⁴ atoms
- [PASS] First rung: 0.43 J on them is 7 keV per atom
- [PASS] First rung: 6.0% of 0.43 J is 1.75 × 10¹⁵ in-band photons
- [PASS] First rung: about five useful photons per atom
- [PASS] First rung: of 21.5 kW, all but 0.25 kW ends as heat in the source
- [PASS] First rung: a 660 mm collector has an area of a third of a square metre
- [PASS] First rung: one nanometre of tin on it weighs 2.4 mg
- [PASS] First rung: eight millionths of a day’s 310 g
- [PASS] First rung: 0.15% per billion pulses at 50,000 a second is 0.65% a day
- [PASS] First rung: a third of a 0.28 nm share is one part in 17,000 of a 1.6 µm signal
- [PASS] First rung: which needs about 7 million detected photons
- [PASS] First rung: a quarter of the 216 nm depth of focus among six is 22 nm each
- [PASS] First rung: at 4° and 4× a 0.28 nm share allows 16 nm of mask height
- [PASS] First rung: a fifth of 17 nm is 3.4 nm of overlay
- [PASS] First rung: nearly four times 0.9 nm
- [PASS] First rung: at 5 Pa a hydrogen molecule travels about 2 mm between collisions
- [PASS] First rung: 5 m of hydrogen at 5 Pa absorbs about 3% (assumed 5×10⁻²⁰ cm² per molecule)
- [PASS] First rung: at 10⁻⁷ Pa of a 100-unit vapour a full layer (10¹⁹ per m²) lands in under two hours
- [PASS] First rung: a 50 nm speck on a 4× mask prints at 12.5 nm
- [PASS] First rung: 1.5 W at the wafer needs 38 W on a half-covered mask
- [PASS] First rung: of which 25 W stay in the mask
- [PASS] First rung: a 152 mm mask plate 6.35 mm thick takes about 250 J to warm one degree
- [PASS] First rung: so 25 W warm it a tenth of a degree a second
- [PASS] First rung: at 5 billionths per degree a 104 mm pattern moves 0.13 nm at the wafer per degree
- [PASS] First rung: the pieces give 170 wafers an hour at 20 mJ/cm²
- [PASS] First rung: and 141 at 30 mJ/cm²
- [PASS] First rung: within 5% of the specified 135
- [PASS] First rung: the fitted wafer swap is 2 s if settling takes 30 ms
- [PASS] First rung: and 5 s if it takes 3.8 ms
- [PASS] First rung: Nikon’s reported 0.4 nm is one and a half times the traced design’s 0.27 nm
- [PASS] First rung: 0.55 nm is about one twenty-fourth of the 13.5 nm wavelength
- [PASS] First rung: at NA 0.30 a k1 of 0.32 prints 14.4 nm lines
- [PASS] First rung: and 13 nm lines at NA 0.30 need a k1 of 0.29
- [PASS] First rung: a focus term of 27 nm at NA 0.2965 is a refocus of 1.2 µm
- [PASS] First rung: 0.21 nm is 0.016 of the 13 nm design wavelength
- [PASS] First rung: and 0.25 nm is 0.019
- [PASS] Second rung: six traced tilt sensitivities of the 0.30 design combine to 0.93 nm per nrad
- [PASS] Second rung: so each mirror may tilt 0.31 billionths of a radian
- [PASS] Second rung: sideways sensitivities combine to 2.07 nm per nm
- [PASS] Second rung: so each mirror may shift 0.14 nm
- [PASS] Second rung: at 9.3° and 4× the image moves 4.1% of a mask height error
- [PASS] Second rung: so a 0.28 nm share allows 7 nm of mask height
- [PASS] Second rung: a quarter of the 150 nm depth of focus among six is 15 nm each
- [PASS] Second rung: 3.9% of a 28.8 nm pitch is 1.1 nm of blur
- [PASS] Second rung: a 60 nm absorber at 6° shadows 3.2 nm at the wafer (both edges, 4×)
- [PASS] Second rung: and 4.9 nm at 9.3°
- [PASS] Second rung: half as large again
- [PASS] Second rung: NA 0.30 at 4× is a cone of ±4.3° at the mask
- [PASS] Second rung: NA 0.33 at 4× is ±4.7°
- [PASS] Second rung: from 5.0° to 13.6° the coating’s best wavelength moves 2.5%
- [PASS] Second rung: from 1.3° to 10.7° it moves 1.8%
- [PASS] Second rung: with a 0.5 nm band the cone’s edge reflects at 73% of the centre
- [PASS] Second rung: against 86% at 6°
- [PASS] First rung: ripples of 0.13 nm scatter 1.5% of the light per mirror
- [PASS] First rung: over six mirrors, 8.5%
- [PASS] First rung: ripples of 0.089 nm scatter 0.7%
- [PASS] First rung: six mirrors each 0.10 nm out of shape give 0.49 nm
- [PASS] First rung: and at 0.04 nm each, 0.20 nm
- [PASS] First rung: one fourteenth of the wavelength is 0.96 nm
- [PASS] First rung: a mirror may sit about 1.5 degrees from its zero-expansion point
- [PASS] First rung: a force held for one sample arrives 25 millionths of a second late
- [PASS] First rung: at peak jerk that is worth 8 times a 0.1% mass error
- [PASS] First rung: a 10 kg mask table at 60 m/s² needs 600 N
- [PASS] First rung: 3.0 nm of simulated movement is 11 times the share
- [PASS] First rung: and 5.8 nm is 20 times
- [PASS] First rung: a point spends 33 ms under a 10 mm plate
- [PASS] First rung: which chills it by 0.12 of a degree
- [PASS] First rung: plates 2.5 mm long must be 10 degrees colder
- [PASS] First rung: 0.51 nm against 3.02 is a sixfold cut
- [PASS] Third rung: the printed spacings sum to the 1,711 mm the patent states
- [PASS] Third rung: an aperture of 0.5 prints 8.1 nm at a difficulty factor of 0.30
- [PASS] Third rung: depth of focus is 54 nm
- [PASS] Third rung: at fourfold reduction the cone at the mask is 7.2 degrees
- [PASS] Third rung: rays meet the mask from 1.5 degrees
- [PASS] Third rung: to 15.8 degrees
- [PASS] Third rung: 0.08 of a wave is 1.1 nm
- [PASS] Third rung: the traced error is 1.8 times the patent's 0.044
- [PASS] Third rung: eight sideways sensitivities sum to 1.25, as a fourfold reduction requires
- [PASS] Third rung: one share over 1.50 nm per nrad allows 0.19 nrad a mirror
- [PASS] Third rung: and over 2.36 nm per nm, 0.12 nm
- [PASS] First rung: settling of 377 ms would leave about 65 wafers an hour
- [PASS] First rung: three simulated shares and seven allowances total 0.82 nm in quadrature
- [PASS] First rung: or 2.4 nm if they simply add
- [PASS] First rung: one mirror share split three ways allows 0.12 nrad of tilt
- [PASS] First rung: 0.08 nm of sideways position
- [PASS] First rung: and 1.1 parts in a billion of curvature
- [PASS] First rung: a fifth of 13 nm would be 2.6 nm, but the machine is held to 0.9
- [PASS] First rung: scaled with line width the target is 1.2 nm
- [PASS] First rung: which is 1.3 times looser
- [PASS] Second rung: scaled with line width the target is 1.0 nm
- [PASS] Second rung: 1.1 times looser
- [PASS] First rung: thin hydrogen at 5 Pa carries about 22 W per square metre per degree across a narrow gap
- [PASS] First rung: one model fitted to both throughputs puts 1.33 W on the wafer
- [PASS] First rung: which is 0.53% of 250 W
- [PASS] First rung: keeping each mirror within 0.08 nm needs about 190 Hz
- [PASS] First rung: locating a mark to 0.09 nm takes under four million photons
- [PASS] First rung: about 6 W are absorbed in the mask
- [PASS] First rung: uncooled, that warms the mask 88 degrees an hour
- [PASS] First rung: holding it within a degree takes gas at about 60 Pa
- [PASS] First rung: the pattern's side beam sits 1.59 apertures from the centre, so one fits beside the main beam but not both
- [PASS] First rung: two beams of strength 1/2 and 1/pi give a contrast of 0.91 at best
- [PASS] First rung: a contrast of 0.81 is an edge steepness of 2.5
- [PASS] First rung: 20 mJ/cm² puts about 3,900 photons on a 17 nm square
- [PASS] Second rung: 13 nm lines at an aperture of 0.30 have a difficulty factor of 0.29
- [PASS] First rung: the optics accept 10.2 mm² steradian in all
- [PASS] First rung: and 1.4 in two poles covering 14% of the aperture
- [PASS] First rung: a 0.2 mm plasma gathered over 5 steradians has 0.16
- [PASS] First rung: so the plasma fits in the poles nine times over
- [PASS] First rung: ten reflections at 67% and a mask at 65% pass 1.2%
- [PASS] First rung: half a metre of glass-ceramic at 20 ppb per degree moves 0.05 nm for 5 mK
- [PASS] First rung: the same length of aluminium moves 11.5 nm for 1 mK
- [PASS] First rung: a mask-alignment error of one share costs 0.07 nm at the wafer
- [PASS] First rung: one share allows a wafer slope of 0.73 microradians
- [PASS] First rung: which is 3.7 nm over 5 mm
- [PASS] First rung: with four illuminator mirrors the reflection count is at most 1.8%
- [PASS] Second rung: so rays meet the mask at up to 12.7 degrees
- [PASS] First rung: a 26 mm sideways step at 15 m/s² takes 83 ms
- [PASS] First rung: longer than the 40 ms a reversal from 0.3 m/s takes
- [PASS] First rung: with the step included the fit puts 1.6 W on the wafer
- [PASS] First rung: which is 0.64% of 250 W
- [PASS] First rung: 6 W crossing 6.35 mm of mask glass sets up 1.3 degrees
- [PASS] First rung: the traced design's own residual is 0.16 nm at best
- [PASS] First rung: and 0.39 nm at worst
- [PASS] First rung: a 0.6 mm plasma would only just fit in the poles
- [PASS] First rung: colour and hydrogen explain 1.2-fold at least
- [PASS] First rung: and 1.3-fold at most
- [PASS] First rung: leaving a factor of 1.4 at least
- [PASS] First rung: or 3 at most
- [PASS] First rung: two tables at 0.19 nm, wafer heat at 0.30 and eight allowances total 0.90 nm
- [PASS] First rung: the patent design's average error of 0.0204 waves is 0.27 nm
- [PASS] First rung: re-optimised, 0.0130 waves is 0.17 nm
- [PASS] First rung: with 0.31 nm left at the field's edges
- [PASS] First rung: and 0.21 nm at worst over the central 1.5 mm
- [PASS] First rung: a computed 1.25% against a published 1.29% is within 4%
- [PASS] First rung: a contrast of 0.69 is a steepness of 2.2
- [PASS] Second rung: 0.56 is 1.8
- [PASS] Second rung: 0.27 is 0.8
- [PASS] Second rung: the steep pole's main beam is about six times weaker
- [PASS] First rung: the textbook depth of focus at this aperture is 216 nm
- [PASS] First rung: a mask-height error counts one sixteenth at the wafer
- [PASS] First rung: counted forward, the first illuminator mirror absorbs up to 83 W
- [PASS] First rung: a clear mask up to 21 W
- [PASS] First rung: and the count delivers up to 4.6 W to the wafer
- [PASS] First rung: counted backward, a clear mask absorbs at least 5.5 W
- [PASS] First rung: and the first projection mirror at least 3 W
- [PASS] First rung: object heights 118 to 122 mm are a strip 1 mm wide at the wafer
- [PASS] First rung: 0.104 nm at that strip's edge is 4% over the 0.1 nm target
- [PASS] Second rung: Bragg's law alone asks for films 0.8% thicker at 9.3 degrees than at 6
- [PASS] First rung: 4.6 thousandths at 60 nm of focus error is 0.28 nm
- [PASS] First rung: and 1.5 thousandths is 0.09 nm
- [PASS] First rung: if the missing light is all lost at the first illuminator mirror it absorbs at least 155 W
- [PASS] First rung: and at most 206 W
- [PASS] First rung: counted backward, a half-covered mask absorbs at least 11 W
- [PASS] First rung: at 11 W instead of 25 the mask warms 0.04 of a degree a second
- [PASS] First rung: and at 18 W, 0.07
- [PASS] First rung: a wavefront share of 0.05 nm among 24 motions is 0.01 nm each
- [PASS] First rung: one overlay share among 24 motions is 0.058 nm each
- [PASS] First rung: at 1.8 nm of image per nm of mirror the last mirror must hold 0.03 nm
- [PASS] First rung: a rigid fourfold-reducing system moves the image three quarters of its own shift
- [PASS] First rung: the plasma's light fits a strip half as wide four and a half times over
- [PASS] First rung: a 1 mm strip crossed at 0.3 m/s at 50,000 flashes a second gives about 170
- [PASS] First rung: one polarisation alone overstates the steepness by about 4%
- [PASS] First rung: a 3 nm blur multiplies the steepness of 17 nm lines by 0.86
- [PASS] First rung: so 2.46 becomes 2.11
- [PASS] First rung: 1 nm of jitter costs 1.7%
- [PASS] First rung: six mirrors at 0.04 nm, counted twice, make 0.20 nm
- [PASS] First rung: the sharpness budget adds up to 0.23 nm
- [PASS] First rung: which is a fifth inside 0.30 nm
- [PASS] First rung: at 0.05 nm per mirror the total would be 0.27 nm
- [PASS] First rung: 0.23 nm left uncorrected moves the pattern 1.2 nm at three standard deviations
- [PASS] First rung: drift, heat and the sensor's error move it 0.28 nm
- [PASS] First rung: seven focus allowances add up to 46 nm
- [PASS] First rung: that is 36% of a 125 nm half-range
- [PASS] First rung: and 70% of the 65 nm left after a 3 nm blur
- [PASS] First rung: a mask height error of 16 nm counts 1 nm in focus
- [PASS] First rung: ten mirrors, mask, colour, gas, scatter and dose margin leave 0.79%
- [PASS] First rung: 1.3 W of 250 W is 0.52%
- [PASS] First rung: so the illuminator's geometry must pass 66%
- [PASS] First rung: 1.3 W at 20 mJ/cm2 across 26 mm is 0.25 m/s
- [PASS] First rung: a field takes 234 thousandths of a second
- [PASS] First rung: 96 fields and a 4 s exchange give 136 wafers an hour
- [PASS] First rung: 136 is four fifths of 170
- [PASS] First rung: a 1 mm strip at 0.25 m/s and 50,000 flashes a second gives 200 flashes
- [PASS] First rung: the plasma fits the matched poles of a 1 mm strip 4.3 times
- [PASS] First rung: 1.5% per flash over 200 flashes is about 0.3% at three standard deviations
- [PASS] First rung: with 0.2% for the meter, dose repeats to 0.39%
- [PASS] First rung: 1% more dose widens a 17 nm space by 0.16 nm
- [PASS] First rung: the line-width terms add up to 0.15 nm
- [PASS] First rung: which is 43% of 0.34 nm
- [PASS] First rung: 786 absorbed photons move 17 nm of edge by 0.3 nm
- [PASS] First rung: 0.9 nm for 13 nm lines scales to 1.18 nm for 17 nm lines
- [PASS] First rung: twelve overlay rows add up to 0.77 nm if independent
- [PASS] First rung: which is 65% of the target
- [PASS] First rung: and 2.57 nm if they simply add
- [PASS] First rung: against 0.9 nm the same rows leave 15%
- [PASS] First rung: 46 nm of focus error slides 34 nm lines by 0.23 nm
- [PASS] First rung: 16 nm of mask height at 3.86 degrees moves the image 0.27 nm
- [PASS] First rung: half a metre at 20 billionths per degree held to 15 thousandths moves 0.15 nm
- [PASS] First rung: 6 W over the whole mask plate is 1.3 degrees across the glass
- [PASS] First rung: over the pattern area it is 2.1 degrees
- [PASS] First rung: the mask is lit about half the time
- [PASS] First rung: counted backward, the mask's front is up to 3.2 degrees warmer
- [PASS] First rung: counted forward, up to 7 degrees
- [PASS] First rung: 7 degrees at 5 billionths per degree moves the field edge 0.46 nm at the wafer
- [PASS] First rung: cooling plates 2.5 mm long sit 5.6 degrees below the wafer
- [PASS] First rung: a warm patch raises about 0.28 nm per watt at one billionth per degree
- [PASS] First rung: so 0.0175 nm of surface allows 0.06 W of unbalanced heat
- [PASS] First rung: one billionth per degree is 0.6 of a degree from the zero-expansion temperature
- [PASS] First rung: a 300 W source used at 250 W holds a fifth in reserve
- [PASS] First rung: with the whole reserve, 1.56 W reach the wafer
- [PASS] First rung: which gives 148 wafers an hour
- [PASS] First rung: the reserve absorbs an illuminator that passes only 55%
- [PASS] First rung: 1 W at the wafer gives 118 wafers an hour
- [PASS] First rung: at 0.05 nm per mirror the sharpness margin is 9%
- [PASS] First rung: counted as a difference between two machines the overlay rows come to 1.08 nm
- [PASS] First rung: which leaves 8% of 1.18 nm
- [PASS] First rung: focus errors of 46 nm either way need a range of 92 nm
- [PASS] First rung: six mirrors each given the whole heat allowance add up to 0.086 nm
- [PASS] Sandbox: a three-quarter-power law means 2.5 times the corrections per halving of overlay

**TOTAL: 459 checks · 459 pass · 0 fail** — All checks pass — the survey is internally consistent.

**CHAPTER 1 · THE ANATOMY OF A SPECIFICATION**

## 01 A MACHINE THAT SHOULD NOT WORK

In the one light source ASML has described in full, a 2019 model, a droplet of molten tin a third the width of a human hair is fired across a vacuum chamber fifty thousand times a second. A laser pulse flattens it into a pancake. A second, far stronger pulse, from a beam that averages the power of ten kitchen kettles, turns the pancake into a plasma forty to eighty times hotter than the surface of the Sun. For an instant the plasma glows in extreme ultraviolet (Extreme ultraviolet, or EUV, is light with a wavelength of 13.5 nanometres — about forty times shorter than visible light and close to soft X-rays. Shorter waves can draw finer lines, which is why chipmakers wanted it. The catch is that almost everything absorbs it, including air and glass, so the whole machine must run in vacuum and use mirrors instead of lenses.) light. That is the lamp.

The lamp is the easy part to describe and the hard part to believe. The light it makes is absorbed by air, by glass, by every material known, so there are no lenses, only mirrors, and each mirror throws away three photons in ten. About a dozen reflections later, roughly one percent of the light is left. With that, by ASML's specification, today's machine draws lines 13 nanometres wide and places each layer of a chip on the previous one to within 0.9 nanometres across a wafer 300 millimetres wide. That is three parts in a billion: hitting a target in New York from Los Angeles to within 12 millimetres. It does this while the wafer rides a table that accelerates harder than a rocket at lift-off, and it does it for a new wafer every 16.4 seconds.

A specification sheet tells you *what* the machine does. This dossier is about *how*. The usual answer is a list of marvels: the brightest lamp, the smoothest mirrors, the fastest stages. Each marvel is real, and each gets its section below. But the list is not an explanation. A perfect mirror in a machine that drifts by a nanometre an hour is useless. The interesting question is what turns good parts into a number you can guarantee.

The answer this chapter proposes, and then tries to break, is a conjecture. **The machine may not be built to a nanometre at all. It may be steered to one.** On this view the hardware supplies stability — things that stay put and repeat — and the accuracy comes from measuring what went wrong, many times a second, and correcting it, loop inside loop. Where that idea holds, it would explain a great deal. It also fails in instructive places, and the last of them is a wall made of physics: there are not enough photons.

*Is the machine built to a nanometre, or steered to one? That is the question.*

## 02 WHAT “BEST IN CLASS” MEANS, IN NUMBERS

ASML sells two families of EUV scanner. They differ in one number, the numerical aperture (Numerical aperture, or NA, measures how wide a cone of light the optics gather and focus onto the wafer. A wider cone can form a finer image, in the same way a larger telescope sees finer detail. The smallest printable feature is proportional to the wavelength divided by the NA. The surprise is the price: the depth of focus — how far the wafer can sit from perfect focus and still print — shrinks with the square of the NA, so a sharper machine is also a far fussier one.). The NXE family has an NA of 0.33; its newest member, the NXE:3800E, first delivered in March 2024 [Shilov Mar ’24], is the workhorse of advanced chip factories. The EXE family has an NA of 0.55 and is called High-NA; its current model, the EXE:5200B, was in customer acceptance testing by the end of 2025 [van Gerven Dec ’25].

Four numbers define the state of the art, and all four are ASML's. **Resolution**: 13 nm for the NXE and 8 nm for the EXE. **Throughput**: at least 220 wafers per hour (Wafers per hour, the machine’s productivity. It is always quoted at a stated dose, because a process that needs twice the light per wafer runs about half as fast. Comparing two throughput numbers without checking that the doses match is the most common mistake in reading a lithography spec sheet.) for the NXE:3800E and 175 for the EXE:5200B. **Overlay (Overlay is how accurately one layer of a chip lands on the layer beneath it. A modern chip has dozens of layers, and a contact that misses the wire it was meant to touch by a few nanometres is a dead transistor. Overlay, not resolution, is often the number that decides whether a factory makes money. It is quoted as a mean plus three standard deviations, so nearly every point on the wafer is inside it.)**: at most 0.9 nm between two different NXE:3800E machines, and 0.7 nm for the EXE:5200B. **Light**: more than 500 watts of EUV from the source the two families share, with 600 watts reported for its top configuration [Maas ’23] [ASML AR ’25] [van Gerven Dec ’25] [van Gerven Feb ’26].

> **REPORTED** — **Non-independent source:** every number in the paragraph above comes from ASML's own slides and annual report, or from trade press relaying ASML and its customers. This dossier found no measurement of an NXE:3800E's or EXE:5200B's overlay or throughput published by anyone else. The numbers also carry fine print. The two throughputs are quoted at different doses (Dose is the amount of light energy delivered to each square centimetre of the wafer, in millijoules per square centimetre. More dose means more photons and a cleaner image, but a slower machine. ASML quotes the NXE at 30 and the EXE at 50, which is why their throughput numbers cannot be compared directly.) (30 and 50 mJ/cm²) and cannot be compared directly. ASML's 2025 annual report gives the NXE:3800E as 220 wafers per hour in its text and 230 in its chief executive's interview. The EXE:5200B is rated at 175, but ASML's own product manager gave 135 as the figure at customer acceptance [TechNews ’26], and trade press reports 125 when two half-size fields must be stitched together [Shilov Sep ’26]. The 0.9 nm is an acceptance-test target, measured against reference wafers. The mundane reading is the likely one: a rated figure is a best case under stated conditions, and a factory sees less — leading fabs were running 2 to 2.5 nm of overlay on real products in 2022 [Peters ’22].

A fifth number, how often the machine is actually running, is the least documented. The most recent public figures for the NXE fleet date from 2022: a little under 90% across installed tools and about 93% for the then-newest model, against about 95% for the older deep-ultraviolet machines [Jones ’22]. The High-NA fleet stood at 84% in July 2026, with ASML forecasting 90% by the end of the year and aiming at 93% [van Gerven Sep ’26]. These too are ASML's figures, relayed by the press.

*The targets are few. Every one of them comes with a dose, a date and a footnote.*

## 03 LIGHT: A TIN PLASMA, AND A NINETY-NINE PERCENT LOSS

Start with the lamp, in the one version whose numbers ASML has published in full: the 250-watt source of 2019. A nozzle fires droplets of liquid tin 27 micrometres across, 50,000 of them a second, each about a millimetre and a half behind the last. Fired around the clock, that is about 310 grams of tin a day [Fomenkov ’17] [Fomenkov ’19]. The laser that hits them is a chain of amplifiers that multiplies a few watts of seed light more than ten-thousandfold [TRUMPF]. Each droplet is hit at least twice. A small pulse flattens it into a disc a few hundred micrometres wide and tens of nanometres thick [Versolato ’19]. Then the main pulse, 0.43 joules of infrared light, turns the disc into a plasma (A laser-produced plasma is a gas so hot that its atoms have lost many of their electrons, created by focusing a laser pulse onto a small target. Here the target is tin and the plasma reaches a few hundred thousand degrees. Stripped tin ions shed energy as light, and at the right temperature much of it comes out at exactly the colour the mirrors can reflect.).

Why tin? Because of a coincidence of atomic physics. Tin atoms that have lost between eight and fourteen electrons all happen to radiate at nearly the same wavelength, 13.5 nanometres, so a plasma containing a mix of them piles its light into one narrow band [Versolato ’19] [Torretti ’20]. Why a carbon-dioxide laser, with its long 10.6-micrometre wavelength? Because long-wavelength light is stopped by a much thinner plasma — a hundred times less dense than one made with an ordinary one-micrometre laser. A thin plasma lets its own EUV light out instead of reabsorbing it [Hemminga ’22]. Those two answers are independent, peer-reviewed physics.

And why the first, flattening pulse? Because a round droplet is the wrong shape to absorb the main pulse. By the source builders' own account, reshaping the target lifted the conversion efficiency (Conversion efficiency is the fraction of the laser’s energy that comes out as EUV light in the narrow band of wavelengths the mirrors accept (the in-band light). By the builders’ account it started near 1% and now sits near 6%. An independent review puts the realistic ceiling near 9%, so most of the possible gain is already in hand — more light now has to come from a bigger laser firing faster.) from about one percent to about six, the single largest gain in the source's history [Fomenkov ’17]. An independent review puts the realistic ceiling near nine percent [Versolato ’19].

Now the accounting. For that 2019 source ASML published the whole chain: 21.5 kilowatts of laser light on the droplets yields 250 watts of EUV at the intermediate focus (The intermediate focus is the point where the collector mirror brings the plasma’s light to a focus, at the doorway between the source and the rest of the scanner. Source power is always quoted there. It is a convention worth knowing, because averaged over time only about 0.3% of the power at intermediate focus reaches the wafer, and the resist absorbs only a fraction of that.), the doorway into the scanner [Fomenkov ’19]. That is 1.2 percent. The rest is lost: 94 percent never becomes EUV of the right colour, and four fifths of the EUV that is made is lost on the way out — it flies in the wrong direction, is absorbed by the gas, or fails to reflect from the collecting mirror.

*(figure: Where the drive laser’s power goes — The one fully published operating point of a shipped source (NXE:3400B/C, 2019): 21.5 kW of CO2 light on the droplets, 6.0% converted to in-band EUV, 250 W delivered under dose control [REPORTED: ASML slides, 2019]. The split is this dossier’s arithmetic on those three numbers. The scanner then delivers, averaged over time, about 0.3% of that 1.2% to the wafer.)*

Then the scanner takes its share. After the doorway the light meets, by this dossier's count, eleven more mirrors, the mask among them. At 67 to 70 percent each, they pass between 1.2 and 2.0 percent. Two thin protective membranes on the way bring that down to between 0.85 and 1.4 percent. That is the best case while light is flowing. The machine is not always exposing: it steps, settles and swaps wafers. Averaged over time, an NXE:3800E printing 220 wafers an hour at 30 mJ/cm² delivers about 1.5 watts to the wafer, which is 0.30 percent of a 500-watt source. The gap between about one percent and 0.3 percent is the idle time plus losses this simple count leaves out. Section 08 returns to it and finds that idle time accounts for part of it and unlisted losses for the rest.

> **OPEN-UNVERIFIED** — **Honest label:** how much electricity does all this take? ASML publishes no figure. The only numbers are an analyst's estimates (about 1,170 kW for an NXE, about 1,400 kW for an EXE) relayed by the press [Shilov Oct ’24]. On that basis 250 W of EUV is 0.021% of the power drawn from the wall, and each watt at the wafer costs on the order of a megawatt. This is claim `S7` in the public ledger and an open challenge: **the first person to confirm or refute it from a primary source gets named credit in the next version.** Claim `O3`, the factor of about three between the mirror count and the delivered power, is open on the same terms; section 08 splits it in two and leaves one half unexplained.

Facing the plasma is a single curved mirror, more than 660 millimetres across in the one published design, that gathers the light and focuses it into the scanner [Feigl ’09]. Published designs etch a fine grating into its surface so that the reflected laser light cancels itself while the EUV reflects normally [Lin ’23]. What stops the tin from coating that mirror? Chemistry. The chamber is filled with thin, flowing hydrogen. It slows the tin ions before they hit the mirror, and it reacts with tin that does land to form a gas that is pumped away. By ASML's account, mirror wear fell from 0.6 percent per billion pulses to 0.15 percent across three machine generations [Fomenkov ’19]. A billion pulses sounds like a long time. At 50,000 a second it is 5.6 hours. For today's sources there is no such published detail; an independent modelling group describes them as running at 50 to 60 thousand pulses a second and up to about 600 watts [Piskin ’25].

One more detail matters for everything that follows. The source is not run flat out. ASML reports that it is held about ten percent below what it could deliver, and that a controller uses the headroom to trim the pulses so the total stays within half a percent of the target [Fomenkov ’17] [Fomenkov ’19]. Each exposure is built from a train of about five thousand pulses [van de Kerkhof ’21], so random pulse-to-pulse flicker also averages down. Any controller needs headroom, and this one's has shrunk — from about 45 percent on early sources to 10 — but a tenth of the machine's hardest-won resource is still spent on control. Remember that trade. It is the first sighting of this chapter's main idea.

**Go deeper: the photon energy, the plasma density, and the efficiency chain**

A photon's energy follows from its wavelength (eq. 1). At 13.5 nm it is 91.8 electron-volts, 14.3 times that of the 193 nm deep-ultraviolet photons the previous generation of machines used. Laser light cannot travel through a plasma denser than a critical density, which falls with the square of the laser wavelength (eq. 2). That is the whole case for the long-wavelength laser: at 10.6 µm the light is absorbed where the plasma is about a hundred times thinner than at 1 µm, thin enough for the EUV to escape. The efficiency chain at the published 250 W operating point is sketched in eq. 3. The 21.5 kW on the droplet at 6.0% conversion makes 1.29 kW of in-band light, emitted into a half-sphere. The collector catches 5 to 5.5 of the available 2π steradians of solid angle. ASML's slide gives a collector reflectivity of 41% without defining it, the gas absorbs perhaps a quarter, and a tenth is held back as dose margin. Multiplied out, that gives 284 to 312 W, not 250 W. The chain as published does not close: 12 to 20 percent is unaccounted for, and this dossier does not know where it goes.

```math
E = \frac{hc}{\lambda} = \frac{1239.842\ \mathrm{eV\,nm}}{13.5\ \mathrm{nm}} = 91.8\ \mathrm{eV} \tag{eq.\ 1}
```

```math
n_c = \frac{\varepsilon_0 m_e \omega^2}{e^2} \;\propto\; \frac{1}{\lambda^2} \tag{eq.\ 2}
```

```math
P_{\mathrm{IF}} \approx P_{\mathrm{laser}} \cdot \eta_{\mathrm{CE}} \cdot \frac{\Omega}{2\pi} \cdot R_{\mathrm{coll}} \cdot T_{\mathrm{gas}} \cdot (1 - m_{\mathrm{dose}}) \tag{eq.\ 3}
```

*The lamp is a triumph of physics and a disaster of efficiency. Both facts matter later.*

## 04 MIRRORS: SHAPED BY A LOOP OF POLISHING AND MEASURING

No single surface reflects EUV well. The trick is to stack them. An EUV mirror is a sandwich of forty to sixty pairs of molybdenum and silicon layers (A multilayer mirror is a stack of alternating thin films — here molybdenum and silicon, each pair about 6.9 nanometres thick. Each interface reflects a tiny fraction of the light, and the thicknesses are chosen so that all those tiny reflections add up in step. It is the same physics that gives soap bubbles and butterfly wings their colour, tuned to one wavelength with atomic precision.), each pair 6.9 nanometres thick, so that the weak reflection from every boundary adds up in step. Two independent laboratories have measured what such a stack can do: 68 to 70 percent [Bajt ’01] [Yulin ’16]. That is the ceiling, and it is why the machine throws away most of its light. It also sets a strict cleanliness budget: by ASML's reckoning, losing one more percent per mirror costs a tenth of the machine's output, and one percent is about five atomic layers of carbon [van Kampen ’16]. Zeiss, which makes the optics of every ASML scanner, lists as its requirement that the layer thickness be controlled to 0.2 percent [Zeiss ’19]. On a 6.9-nanometre pair that is 14 picometres, a fraction of the width of one atom — achievable as an average over the stack, since no single boundary is that sharp.

The shape of the mirror matters as much as its coating. The measure is figure error (Figure error is how far a mirror’s actual surface departs from its ideal mathematical shape, as a root-mean-square average over the surface. For EUV mirrors it is quoted in picometres — trillionths of a metre. A typical atom is about 200 picometres across, so these surfaces are correct, on average, to a fraction of an atom. That is possible only because the average is taken over an enormous number of atoms.). Zeiss reports that its mirrors are polished to about 50 picometres, and that its newest and largest, for the High-NA machine, target about 20 [Zeiss ’18] [Zeiss ’21]. The popular way to convey this is to scale the mirror up to the size of Germany and say the bumps would be a tenth of a millimetre high. As arithmetic it works, if the mirror is 0.4 metres across (this dossier's assumption): 50 picometres scales to 106 micrometres across 850 kilometres. But be careful with the analogy. It exists in at least four versions, from Zeiss and ASML (one swaps Germany for France), with bumps of 15 micrometres, 20 micrometres, 100 micrometres and one millimetre. They cannot all describe the same mirror, and ASML's one millimetre is not consistent with the picometre figures at all.

The more revealing number is on the same Zeiss slide. The instruments that measure the mirror repeat to about 10 picometres and agree with each other to about 20. So the mirror departs from its ideal shape by only two and a half to five times what the instrument can resolve. Zeiss names the method — computer-controlled polishing, then removing material atom by atom with an ion beam, then interferometry — and says in its own words that manufacturing and metrology “are closing the loop” on the shape. Measure, remove a little, measure again. Whether the measurement is what finally limits the mirror, Zeiss does not say.

> **REPORTED** — **Non-independent source:** the 50 pm and 20 pm figure errors, the 10 pm and 20 pm metrology numbers, and the 0.2% coating requirement are Zeiss's own slides, and a slide reports a best or typical case chosen by the maker. The nearest outside check this dossier found is a research instrument at Berkeley built around a smaller set of Zeiss EUV optics, whose operators measured a combined optical error of 0.31 nm [La Fontaine ’25]. That is the size of error picometre-class mirrors should produce, but it is a different instrument, not a production scanner. The ordinary alternative reading of the mirror numbers also deserves equal weight: a factor of two and a half to five between a part and its gauge is normal good practice in any precision workshop, and need not mean the gauge is the limit.

### Two constraints explain the strangest feature of the newest machine

The pattern to be printed lives on a mask, and the mask is itself a mirror. Light cannot pass through it, so it must arrive at an angle and leave at an angle — six degrees off vertical in the NXE. The incoming cone of light and the outgoing cone must not overlap. That is the first constraint, and it is sharp. The cone's half-angle at the mask is set by the numerical aperture divided by the machine's reduction ratio (A scanner projects a reduced image of the mask onto the wafer. The NXE shrinks the mask pattern four times in both directions. Anamorphic optics shrink it by different amounts in the two directions — four times one way and eight times the other — so a circle on the wafer is an ellipse on the mask. It is an unusual design, used because the alternative did not fit.). For the NXE, at 0.33 and four times reduction, the half-angle is 4.7 degrees. It fits inside six. For a 0.55 machine at four times reduction it would be 7.9 degrees. It does not fit. A six-degree tilt allows a numerical aperture of at most 0.42.

Why not simply tilt the light more? That is the second constraint. The mask's own multilayer coating reflects well only over a limited range of angles, and the pattern on the mask is a raised layer that casts longer shadows the more obliquely it is lit. The designers considered a nine-degree tilt and rejected it [Heil ’15].

*(figure: The cone that must fit at the mask — The half-angle of the light cone at the mask, arcsin(NA / reduction), must stay below the tilt of the incoming light or the incoming and reflected cones overlap. Curves are computed from that formula; the tilt angles are from Zeiss and ASML design papers [CITE: Heil et al. 2015; Zeiss 2024]. At 4× the limit is NA 0.42. At 8× the same limit is not reached until about NA 0.75–0.85, which is where ‘Hyper-NA’ studies begin. A second constraint, not drawn, stops the tilt itself from growing: the mask reflects well only over a limited range of angles.)*

The way out was to shrink the mask image eight times instead of four, but only in the direction in which the light is tilted. At eight times, the half-angle drops to 3.9 degrees and fits again. The cost is immediate and permanent: a standard mask is 132 millimetres long, and 132 divided by eight is 16.5. The High-NA machine exposes a field half the size of its predecessor's, so it must make twice as many exposures per wafer, so its stages had to become much faster [Heil ’15] [Hsu ’17] [Zeiss ’24]. The geometry here is plain arithmetic, recomputed by this page's checks; the design values are the designers' own disclosures. In September 2026 ASML and TSMC announced a plan to move the industry from 6-inch to 12-inch masks, in production by 2033 [TSMC ’26]. That is how much the halved field costs.

The tilted light has one more cost. The pattern on the mask is tens of nanometres thick, several wavelengths tall, and light arriving at an angle casts shadows from it that shift and blur the image. Simulations put the resulting focus differences at tens of nanometres [Erdmann ’17]. But these errors are the same every time, so they are computed in advance and designed out of the mask and the illumination. Hold on to that: an error that repeats can be removed before it happens.

> **OPEN-UNVERIFIED** — **Honest label:** several numbers you will find quoted for the current optics could not be traced to any primary source for this dossier, and are therefore not asserted here: a combined optical error (wavefront error) below 0.2 nm for the NXE:3400 and later; any wavefront or stray-light figure for the EXE; the number of mirrors in the EXE projection optics (often given as eight); and the diameter of its largest mirror (often given as about 1.2 m). The newest published system numbers are from 2012: wavefront error below 0.4 nm and stray light of about 4% for the first NXE:3300 optics [Lowisch ’12]. A textbook estimate says that if the mirrors are at 50 pm, six of them should give about 0.24 nm, which is consistent with the folklore but does not confirm it. This is claim `O6` in the ledger: **the first person to supply a primary source gets named credit in the next version.**

**Go deeper: the Bragg condition, the cone inequality, and what a picometre of figure costs**

A multilayer reflects when the path difference between reflections from successive pairs is one wavelength (eq. 4). Near normal incidence that puts the pair thickness at about half the wavelength; the measured 6.9 nm is slightly more than 13.5/2 because the wave travels a little faster inside the stack. The no-overlap condition at a reflective mask says the half-angle of the light cone must be smaller than the tilt of its central ray, called the chief ray (eq. 5, with numerical aperture NA at the wafer and reduction ratio *M*). A surface error of height *σ* on a mirror delays the reflected wave by twice that; six mirrors with independent errors add as the square root of the sum of squares, and roughness at finer scales scatters light out of the image altogether (eq. 6). With 50 pm of figure error the first relation gives 0.24 nm. With 100 pm of roughness the second gives 0.87% per mirror, about 5% over six mirrors — close to the 4% stray light measured on the 2012 optics. Roughness at these fine scales cannot be corrected once the machine is built. It has to be polished in.

```math
m\lambda = 2d\cos\theta \quad\Rightarrow\quad d \approx \frac{\lambda}{2} \tag{eq.\ 4}
```

```math
\arcsin\!\left(\frac{\mathrm{NA}}{M}\right) \lt \theta_{\mathrm{chief}} \quad\Rightarrow\quad \mathrm{NA}_{\max} = M \sin\theta_{\mathrm{chief}} = 4\sin 6^\circ = 0.42 \tag{eq.\ 5}
```

```math
\sigma_{\mathrm{wavefront}} \approx 2\sigma\sqrt{6}, \qquad \mathrm{scatter\ per\ mirror} \approx \left(\frac{4\pi\sigma}{\lambda}\right)^{2} \tag{eq.\ 6}
```

*By Zeiss's own description, a mirror correct to a fraction of an atom is made by a loop: polish, measure, repeat.*

## 05 MOTION: FROM EIGHTY MICROMETRES TO UNDER ONE NANOMETRE

The image is formed through a narrow slit, and the mask and the wafer slide past it together, the mask four or eight times faster than the wafer. The wafer rides a table that floats on magnetic fields in the vacuum. ASML says the High-NA wafer table accelerates at 8 g and the mask table at 32 g, twice and four times the previous machine [ASML ’24]; other ASML pages give different figures for unnamed models, and the conflict is unresolved. ASML's comparison for the mask table is a racing car reaching 100 km/h in 0.09 seconds, and the sum checks out at 31.5 g. At its rated speed the EXE:5200B has at most 0.11 seconds for each half-size field — ASML's own model counts 188 of them on a wafer [van Schoot ’22].

How does a table moving that violently land within a nanometre? ASML says the position of the wafer table is measured about 20,000 times a second by sensors good to about 60 picometres [ASML mechatronics]. Sixty picometres is 7 percent of the 0.9-nanometre overlay target. The sensor is far finer than the result it serves.

ASML's own control engineers have described how the motion is organised [Heertjes ’20]. The table is really two tables: a coarse one that makes the long moves to within micrometres, carrying a fine one that is held to a nanometre or better over a travel of only micrometres. The fine table's position is read by laser interferometry off a block of mirrors. The planned motion is dealt with in advance: the motors are told what force the trajectory will need, with a correction for how the table flexes as it accelerates. Feedback then only has to fight what nobody predicted. And the exposure happens at constant speed — by the engineers' account the mask typically moves at 1.2 metres a second, which puts the wafer at 0.3 — so the violent part is over before the light comes on. Their worked example uses a feedback loop that can push back against disturbances slower than about 300 cycles a second, on a table that behaves as one rigid piece up to about 500. Its measurements are sampled 5,000 times a second, not 20,000; the two ASML figures presumably describe different machines.

The same pattern repeats one level up. By ASML's account, a wafer arrives on the table placed only to within about 80 micrometres — the robot that carries it is no better than that. A sensor then reads tens of marks left on the wafer by earlier layers, in several colours of light, and works out where the wafer actually is, how it has stretched, and how it is tilted, to a fraction of a nanometre [Mathijssen ’21]. In one pass the machine closes a gap of about ninety thousand to one.

*(figure: Six decades of length in one machine — Lengths the machine controls, on one logarithmic axis. Mirror figure, overlay target, arrival placement and droplet size are vendor figures [REPORTED: Zeiss 2021; ASML 2019, 2021, 2023]; the wavelength is established. The lower row is the same wafer before and after the alignment sensor has read its marks.)*

Heat is the other enemy. A silicon wafer that warms by a thousandth of a degree grows by 0.8 nanometres across its width. The scanner's interior is held at about 5 pascals of hydrogen, a twenty-thousandth of ordinary air pressure [van de Kerkhof ’21], so there is no air to carry heat away and no suction to hold the wafer down. The wafer is held by electric fields instead, and ASML engineers describe bleeding a little extra hydrogen into the gap beneath it to conduct heat, through a valve on the moving table that switches in five thousandths of a second [Donose ’20].

ASML quotes overlay at three nested levels. For the NXE:3800E the acceptance targets are at most 0.8 nm when the same machine prints both layers on the same table and at most 0.9 nm when two different machines print them; and ASML says the machine supports 1.4 nm on a customer's product [Maas ’23]. The previous model's figures were 0.9, 1.1 and 1.7 [Mastenbroek ’21]. What share of the 1.4 is the machine's own? It depends on how errors combine, and ASML does not say. If the contributions are random and independent they add as squares, and the machine's 0.9 accounts for 41 percent of the total, with the customer's process — which bends and stresses the wafer between layers — adding the larger part, 1.07 nm. If they are systematic they add directly, and the machine accounts for 64 percent. The truth lies between.

> **OPEN-UNVERIFIED** — **Honest label:** the mechanical heart of this section is thinly sourced. The stage accelerations, the 20,000 measurements a second and the 60 pm sensors come from ASML web pages, and the page with the last two is not specific to any model. The published stage accuracy is a single 2017 test of a prototype (0.37 nm against a 1.1 nm requirement) [van Schoot ’17]. Since the first draft the author supplied the control engineers' tutorial, and it has been read in full [Heertjes ’20]. It gives the architecture and worked examples, not the specifications. Still not found in any source this dossier could open: how the error budget divides between steady offset and vibration, settling times and scan speeds for a named machine, and the number of marks read on an EUV machine. The three overlay numbers are two targets and one stated capability, not measurements, and how they combine is unknown. Claims `M3` and `M5` in the ledger: **named credit to whoever supplies the primary numbers.**

*By ASML's account the table is watched twenty thousand times a second, by something fifteen times finer than the answer.*

## 06 THE CONJECTURE: IS THE PRECISION STEERED RATHER THAN BUILT?

Three sections, three sightings of the same thing. The lamp is run below its limit so that a controller has room to trim it. The mirror is shaped by a loop of polishing and measuring. The table is told where it is twenty thousand times a second. Here is the conjecture that would tie them together.

**We conjecture that ASML reaches its precision by turning problems of accuracy into problems of measurement.** On this view the hardware is built to be stable and repeatable: glass that barely expands, a frame that does not shake, a vacuum, temperatures held steady. It is not built to be right. An error that repeats is then treated as a signal: measure it, model it, subtract it. An error that is random is treated as noise: average it over many samples, and it shrinks as the square root of their number. And the corrections are stacked by speed. Each loop (A feedback loop measures a result, compares it with the target, and adjusts something to shrink the difference — a thermostat is the everyday example. Feed-forward is its faster cousin: predict the disturbance before it happens, from a model, and cancel it in advance. A lithography scanner runs both kinds at once, at timescales from millionths of a second to years.) handles what the faster ones beneath it cannot see: slow drift, errors in the sensors themselves, the shape of the next wafer.

Here is the ladder as this dossier has pieced it together, fastest loop first, with the standing of each rung in brackets. Every 20 millionths of a second, a droplet's own flight triggers the laser that hits it; from the patent's stated targeting accuracy of 5 micrometres, this dossier computes a timing window of about 67 billionths of a second at 75 metres a second [US 8,809,823] [a patent: design intent for an earlier machine]. Over each train of pulses, the dose controller trims the lamp [ASML's account, 2017–19]. Twenty thousand times a second, the table's position is measured [ASML web page]. Before every wafer, marks and heights are measured, and models of how the mirrors, the mask and the wafer are warming adjust the optics [ASML's descriptions; details unpublished]. After every batch, separate measuring machines find errors the scanner cannot see in itself and send back corrections field by field [ASML's descriptions]. At intervals, test wafers pull each machine back to its baseline and to its neighbours [inference; the schedule is unpublished]. Over months, in Oberkochen, interferometers steer the polishing of each mirror [Zeiss's account]. And over years, data from the whole fleet — ASML says up to 31 terabytes per machine per week [ASML measuring] — comes back as upgrades [inference].

Five observations are consistent with this picture. None of them excludes the alternatives. First, ASML's long-time technology chief described the technology's history in just these terms: over four decades overlay improved about a thousandfold while the number of things the machine could correct grew about ten-thousandfold [van den Brink ’16]. That is ASML describing itself, and ASML's name for its strategy, “holistic lithography”, is this same idea. Second, the measuring instruments are finer than the results: the table's sensor is fifteen times finer than the overlay target. Third, the lamp spends a tenth of its output on control. Fourth, a wafer that arrives 80 micrometres out of place leaves printed to a nanometre, which no amount of careful building could achieve without a measurement in between.

A fifth observation is the strongest, because it comes with numbers and from the people who build the loops. ASML's control engineers write that the heat of the exposure, left alone, distorts the wafer under the slit by an unacceptable amount. Two corrections deal with it. A pair of cold plates hovering just above the wafer on either side of the slit, switched on and off with the light, cuts the distortion about tenfold. Then a computer model of the wafer and its clamp, with twenty to forty thousand variables, predicts what is left and shifts the table to cancel it, which the engineers say would cut the error about sixfold more [Heertjes ’20]. The mask gets similar treatment: its heating error is called unacceptably large if left uncorrected, and is corrected before each wafer from sensor readings, with a model running alongside the machine described as the coming improvement. Two loops for one source of error, in the makers' own words. Multiplied together — the multiplication is this dossier's, and the two figures are not measured on quite the same quantity — they come to a factor of about sixty.

The bookkeeping behind all this is old. Around 1999 the machine-to-machine overlay budget of an ASML stepper was about 60 nanometres, broken down into dozens of small allowances — so much for the frame, so much for the interferometer [Muller ’03]. Today's 0.9 nanometres is 67 times tighter. Whether more of today's entries are closed by a sensor than by a tolerance is exactly what this dossier could not find out.

> **OPEN-UNVERIFIED** — **Honest label:** the conjecture is this dossier's reading, it overlaps heavily with how ASML and Zeiss describe themselves, and nobody — human or machine — has checked it against numbers. Stated so that it can fail: **for overlay, dose and focus, the error the machine would make with a given loop held fixed is at least ten times its specification, and the loop removes it.** Two such ratios are now known, both from ASML: 80 micrometres of wafer placement against 0.9 nm, about ninety thousand; and the heat of exposure in the wafer, cut about tenfold by active cooling and, by the engineers' account, about sixfold more by a model. Both are the maker's figures, and the second pair are reduction factors, not yet an error measured against a specification. Section 08 adds this dossier's own estimates for heat. The others — how far the table strays between measurements, how much the lamp flickers pulse to pulse — sit in papers this dossier could not open (section 12 lists them). A published error budget showing those ratios near one would refute it. The alternative it must beat is the ordinary one: that this is simply good precision engineering, in which stable hardware supplies repeatability and calibration supplies accuracy, as in any instrument, and that calling it “steering” adds nothing. A further objection this draft has not researched: other makers of lithography machines also built around nested control, and did not bring EUV to production, so loops would be at most necessary, not sufficient. This is claim `T1` in the public ledger and an open challenge: **the first person to confirm or refute it from the primary literature gets named credit in the next version.**

### Five things the conjecture does not explain

An idea is only worth as much as the cases it fails on, so here they are, stated as prominently as the idea itself.

**It does not explain throughput.** Wafers per hour are bought with photons, and the photon budget of section 03 is a chain of losses fixed by physics: conversion capped near 9 percent, reflection capped near 70 percent per mirror, a dozen mirrors, a gas that absorbs. No loop recovers a photon that was never made. ASML's answer has been a bigger laser firing faster. The decisions that made the machine possible at all — tin, the long-wavelength laser, the flattening pulse, the lopsided optics — were discoveries, not corrections.

**It does not explain reliability.** Whether the machine is running is governed by where the tin goes, how fast hydrogen cleans it up, how quickly a worn part can be swapped. That is chemistry and modular design. High-NA at 84 percent against an aim of 93 shows how much of this is still ground out in the field.

**It does not cover what must be built in.** The fine-scale roughness of a mirror scatters light out of the image, and nothing in the running machine can put it back; it has to be polished in at the factory. The same goes for the thickness of the coating layers and the stiffness of the frame. Steering needs something stable to steer.

**The machine's loops are blind outside the machine.** What a customer's process does to a wafer between layers is invisible to the scanner unless separate measuring tools report it. That is where a large part of the on-product overlay comes from.

**And it stops at a wall.** A loop can only correct an error it can measure before the error is made. The last error in the chain is not like that. It is made fresh, at random, in every square nanometre of every wafer, and it is the subject of the next section.

*Measure what repeats. Average what doesn't. If the conjecture is right, what is left over is the frontier.*

## 07 WHERE CORRECTION ENDS: COUNTING PHOTONS

Light comes in packets. An EUV photon carries 91.8 electron-volts, about fourteen times the energy of the deep-ultraviolet photons used before. So for the same energy delivered to the wafer there are fourteen times fewer of them. At a dose of 30 mJ/cm², 20.4 photons land on each square nanometre. The light-sensitive film, the resist (Photoresist is the light-sensitive coating on the wafer. Where light is absorbed, a chemical change lets a developer wash the film away (or leaves it behind), turning the projected image into a physical pattern. For EUV the film must be very thin — tens of nanometres — so it catches only a small fraction of the photons that hit it.), is only about 30 nanometres thick and catches about 14 percent of them [Fallica ’17]. That leaves 2.8 absorbed photons per square nanometre. These are illustrative inputs — ASML's reference dose and a typical film — not any factory's settings.

*(figure: How few photons draw the pattern — Photons absorbed per square nanometre of resist, from dose ÷ photon energy × absorbed fraction (model lines). Absorption strengths are measured values: about 5 per micrometre for organic resists and 11–14.7 per micrometre for research tin-based resists, drawn here at the midpoint [CITE: Fallica et al. 2017]. The doses 30 and 50 mJ/cm² are ASML’s throughput reference doses, not disclosed factory settings.)*

Now think about the edge of a printed line. Whether a given spot ends up as line or as gap depends on how many photons happened to be absorbed near it. Photons arrive at random, like raindrops; a patch that expects 100 will get 90 one time and 110 the next. A rough estimate, with assumed numbers: a stretch of edge 13 nanometres long, smeared over a depth of 5 nanometres, in light at half its full brightness, absorbs about 92 photons. The random swing on 92 is about ten percent. For an image of ordinary sharpness, a ten percent swing in light moves the edge by about 0.7 nanometres. That is one standard deviation. Specifications are quoted at three sigma (Three sigma means three standard deviations: the range that contains nearly all — about 99.7% — of a randomly varying quantity. Chip specifications are quoted this way because a chip has billions of features and nearly all of them must work. A one-sigma figure has to be multiplied by three before it is compared with a specification.), and at three sigma the estimate is about 2 nanometres for a single edge — more than twice the machine's machine-to-machine overlay target, from photon counting alone.

The estimate is crude, and it has two adjustable inputs, so it proves little by itself. But measurements made by others land in the same range. Fractilia and Intel made lines at a 21-nanometre pitch (Pitch is the distance from one line to the next identical line — the width of a line plus the gap beside it. It is the honest measure of how densely a pattern is packed. Half the pitch is the typical feature size. Chip generations have marketing names like ‘3-nanometre node’ that are not dimensions of anything; the real pitches are several times larger.) by printing with EUV at double that pitch and then halving it with a deposition step. The gaps defined by the EUV exposure varied from place to place by 2.09 nm (three sigma, measured over 8-nanometre stretches), while their average drifted across the wafer by only 0.33 nm [Mack ’24]. The local, random variation was six times the wafer-wide one. The size of that ratio depends on how long a stretch is measured, and the experiment says nothing about what the scanner corrected; what it shows is that the random part is large.

Worse than rough edges are outright failures: two lines that bridge, a line that breaks, a contact hole that never opens. Their probability rises steeply on both sides of a narrow safe window, and more light pushes back one cliff but not the other [Leray ’19]. Chris Mack of Fractilia puts this family of random effects — stochastics (Stochastics is the industry’s word for random, feature-to-feature variation in printed patterns: rough edges, lines of uneven width, and occasional missing or merged features. It comes from the graininess of light and of chemistry — a small number of photons absorbed, a small number of molecules reacting. Unlike most errors in lithography, it cannot be measured in advance and subtracted, because it is different every time.) — at about half of the total budget for where an edge may land, at the generation of chips marketed as 3 nanometres [Peters ’22].

This is part of why EUV has never been run in production anywhere near its theoretical resolution. In the standard formula, the smallest feature equals a factor called k1 times the wavelength over the numerical aperture, and optics alone would allow k1 to reach 0.25. ASML's 13 nm and 8 nm correspond to k1 of 0.32 and 0.33. The tightest High-NA lines published with a measured electrical yield are at a 20-nanometre pitch — lines 10 nm wide, not 8 — further still from the limit [imec ’25]. Two things hold the practical limit above the optical one: the shadows cast by the thick mask, and the photons.

The honest statement of the wall is a little broader than photon counting. Each absorbed photon releases a small spray of electrons that wander a few nanometres before triggering chemistry, and the chemistry is grainy too. There is also a floor of bridging defects whose origin, by imec's account, has not been identified [Leray ’19]. The uncorrectable term is the statistics of a small number of discrete events per feature. No loop reaches it, because there is nothing to measure until it has already happened.

Could cleverer light help — light whose photons arrive more evenly than raindrops? No, and this part needs no assumptions about the lamp. Even a perfectly regular stream of photons would be thinned at random by the resist, which absorbs only 13.9 percent of them. Random thinning of that depth restores at least 86 percent of the raindrop noise, so the best conceivable light would cut the fluctuation by about 7 percent. And no such light could survive a path that loses more than 99 percent of it on the way. The only levers are the plain ones: more absorbed photons, a sharper image, less smearing.

> **OPEN-CAVEATED** — **Verified within a stated scope:** the opposite worry is that light from a hot plasma is clumpier than raindrops, adding noise on top. Within a simple model it is not, to within a few percent. A hot body in equilibrium puts a fixed average number of photons into each independent wave pattern it can emit, set only by its temperature: at 92 electron-volts that number is 1 percent for a plasma at 20 eV and 11 percent at 40 eV, and the extra clumping is at most that. A second estimate, counting the wave patterns directly for a flash under 100 billionths of a second long [van de Kerkhof ’21], agrees: between 0.3 and 3 percent. After the losses on the way to the wafer the effect is diluted to nothing. **The caveat:** both estimates treat the plasma as a simple thermal emitter, and the second assumes an emitting region half a millimetre across, which is not in any source read here; a smaller region gives a larger number. Closing the caveat is bounded work: a proper emission model, or a measured source size. Claim `Q1b` in the ledger.

**Go deeper: photons per square nanometre, the edge estimate, and why the light is as random as raindrops**

One millijoule per square centimetre is 10⁻¹⁷ joules per square nanometre, so a dose *D* delivers the photon density of eq. 7, and a film of thickness *d* and absorption strength *α* absorbs the fraction in eq. 8. The edge estimate treats the count *N* of photons absorbed near an edge as a random (Poisson) count, whose typical fluctuation is 1/√*N* of itself. An image whose brightness changes by a factor NILS across one feature width converts that into the displacement of eq. 9. The averaging area (13 nm by 5 nm) and the value NILS = 2 are assumptions chosen to be typical; the estimate ignores the electron spray and the chemistry, which add further randomness. For the question of quieter light: if a stream with noise level *F* (1 for raindrops, 0 for perfectly regular) loses all but a fraction *η* of its photons at random, the noise level becomes that of eq. 10; with *F* = 0 and *η* = 0.139 it is 0.861. For the question of clumpier light: a thermal emitter at temperature *T* puts the number of photons of eq. 11 into each mode — each independent wave pattern, defined by direction, colour and polarisation — and light in *M* such modes carrying *n̄* photons fluctuates as in eq. 12, so the excess over raindrop noise is just the number of photons per mode. As a cross-check, a band 2% wide at 13.5 nm stays in step with itself for only 2.25 femtoseconds, so a flash of 10 to 100 nanoseconds contains millions of independent time slices; a source half a millimetre across radiating into 5 steradians contains about ten billion independent directions; and dividing the roughly 1.4×10¹⁵ collected photons per pulse among them all gives between 0.3% and 3% of a photon per mode.

```math
n = \frac{D}{E_{\mathrm{photon}}} = 0.680\ \mathrm{nm^{-2}} \times D\,[\mathrm{mJ/cm^2}] \tag{eq.\ 7}
```

```math
f = 1 - e^{-\alpha d} = 1 - e^{-5\ \mu\mathrm{m}^{-1} \times 0.030\ \mu\mathrm{m}} = 13.9\% \tag{eq.\ 8}
```

```math
\delta x \approx \frac{\mathrm{CD}}{\mathrm{NILS}} \cdot \frac{1}{\sqrt{N}} = \frac{13\ \mathrm{nm}}{2} \cdot \frac{1}{\sqrt{92}} \approx 0.7\ \mathrm{nm} \tag{eq.\ 9}
```

```math
F_{\mathrm{out}} = 1 - \eta\,(1 - F_{\mathrm{in}}) \tag{eq.\ 10}
```

```math
\bar n_{\mathrm{mode}} = \frac{1}{e^{E/k_B T} - 1} \tag{eq.\ 11}
```

```math
\mathrm{Var}(n) = \bar n\left(1 + \frac{\bar n}{M}\right) \tag{eq.\ 12}
```

*However good the steering, the last error is the graininess of light itself.*

## 08 A REALITY CHECK FROM FIRST PRINCIPLES

Several numbers in this chapter could not be traced to a primary source. A physicist's fallback is to ask whether they are at least the right size. This section does that with simple physics and the figures already on this page. None of it is evidence that a number is true. It is evidence about whether it could be.

### The optics: 0.2 nm is what picometre mirrors give

Section 04 declined to assert the often-quoted figure of 0.2 nm for the combined error of the optics. But the textbook rule in that section's drawer gives exactly that scale. Six mirrors each wrong by 50 picometres add up to 0.24 nm, and by 40 picometres to 0.20 nm. Zeiss says its mirrors are below 50. For the High-NA mirrors, at a target of 20 picometres, the same rule gives 0.10 nm for six mirrors or 0.11 for eight. An error of 0.2 nm is one sixty-eighth of the wavelength, which leaves the image 99 percent as sharp as a perfect one. The folklore number is the size physics allows.

### The scan: three routes to the same speed

How fast does the wafer move under the light? No specification says. But three ASML sources imply it, for the machine of 2019. The specification page for the NXE:3400C gives two throughputs: at least 170 wafers an hour at a dose of 20 mJ/cm², and at least 135 at 30 [ASML NXE:3400C]. The extra light costs 5.5 seconds a wafer. If all of that is exposure time, the wafer is under the light for 11 seconds at the lower dose and 16.5 at the higher, and its 96 fields of 33 millimetres pass at 0.29 and 0.19 metres a second. Second, ASML physicists describe each exposure as a train of about five thousand pulses [van de Kerkhof ’21]; at 50,000 pulses a second that is a tenth of a second a field, or 0.33 metres a second. Third, the control engineers' tutorial says the mask typically moves at 1.2 metres a second [Heertjes ’20], which is 0.3 at the wafer. Three routes give about 0.3 metres a second at the lower dose.

### The dose: a few hundred flashes for every point

At 0.3 metres a second under a slit 1.5 to 2 millimetres wide (the width is this dossier's assumption), each point on the wafer sits in the light for 5 to 7 thousandths of a second and receives 250 to 330 pulses. Random flicker averages down as the square root of that number, sixteen- to eighteen-fold. So to hold the total within half a percent at three sigma, each pulse only needs to be steady to about 3 percent. That is an ordinary demand on a pulsed source with a controller, and a slower scan at a higher dose only eases it. The dose figure is the size physics allows.

### The light budget: the mirror count looks too generous

One caution first, from the second referee pass. The figures in this subsection assume that the machine spends the same time not exposing at both doses, and that light alone sets its speed at both. This dossier's own throughput sum in section 09 uses different turnaround times at the two doses; fitting one model to both throughputs on that basis gave 0.24 to 0.28 metres a second, 1.2 to 1.45 watts and 0.50 to 0.58 percent. A third referee then showed that the correction overshot. Between fields the table must also step 26 millimetres sideways, which takes about 83 thousandths of a second whatever the dose, longer than the turnaround; with that included, the fit returns the figures of this subsection (0.3 metres a second, 1.6 watts, 0.64 percent). So the range the two throughputs support is 0.24 to 0.31 metres a second, 1.2 to 1.6 watts and 0.49 to 0.64 percent (claim `H4`), and everything that follows is a conjecture about scale within it.

The same two throughputs measure something section 03 could only estimate. Ten more mJ/cm² on 96 fields is 8.2 joules; if it takes 5.5 seconds to deliver, the wafer receives 1.5 watts while the light is on. That is 0.60 percent of that generation's 250 watts at the doorway. The pulse trains agree: five thousand pulses of 5 millijoules, at 0.60 percent, put 0.15 joules on a field, and 20 mJ/cm² needs 0.17. Counting mirrors gave 0.85 to 1.4 percent. So the count of section 03 is too generous by a factor of 1.4 to 2.3, and if the machine cannot scan as fast as its light allows at the lower dose, by more. Something between the doorway and the wafer loses light that a list of mirrors and membranes does not show.

That splits the factor of about three in claim `O3` in two. At 30 mJ/cm² the light is in use for 16.5 of every 26.7 seconds, about six tenths of the time; the rest is stepping, measuring and swapping wafers. Six tenths of 0.60 percent is the 0.37 percent that machine delivers averaged over time. Idle time accounts for a factor of 1.6. Unlisted losses account for the remaining factor of 1.4 to 2.3. One candidate is colour, and it turns out to be a small one. A source maker's patent gives the numbers: one mirror reflects a band 0.6 to 0.7 nm wide, and ten in a row pass a band of about 0.27 nm [US 7,394,083], which is the very band in which source power is quoted. Light at the edges of that band still gets through at only half strength, so counting each mirror at its best over-counts the light by a factor of about 1.2 to 1.3. An earlier version of this section assumed a narrower mirror band and put the factor at 1.6 to 1.7; that was wrong. A factor of 1.1 to 1.9 is still unexplained. A second candidate is roughness. By the scattering rule used for the mirrors in section 09, fine roughness of 0.07 to 0.15 nm, the range two makers have published [Lowisch ’07] [Cummings ’13], would cost 0.4 to 2 percent a mirror and a factor of 1.05 to 1.24 over eleven, but only if the reflectivities counted here were measured on smoother test pieces. Whether they were is not established. Carried forward, the estimate makes a prediction. If the optics of an NXE:3800E pass the same 0.60 percent of 500 watts, it has 3.0 watts at the wafer, exposes for about 8 of its 16.4 seconds, and is expected to scan at about 0.4 metres a second at 30 mJ/cm², twice the 2019 machine's speed at that dose.

### The stages: the accelerations fit together

ASML's two High-NA accelerations look arbitrary until they are divided. The mask moves eight times as far as the wafer in the scan direction, so a mask table at 32 g allows the wafer exactly 4 g along the scan. The wafer table's 8 g is then for the sideways step between fields, where the mask does not have to follow: 26 millimetres takes 36 thousandths of a second at 8 g, out of the 109 available for each field. If the wafer moves at 0.3 metres a second, the mask moves at 2.4 and can reverse in 15 thousandths of a second. The numbers are consistent with each other and with the time available.

### The sensor: one part in 2,600 of a fringe

A laser interferometer counts light waves. With an ordinary red laser and a beam that goes out and back twice, the signal repeats every 158 nanometres of travel. Reading 60 picometres means dividing that repeat into 2,600 parts, which is routine electronics. What usually spoils such a measurement is air: a change of one part in a hundred million in the air's optical density along a 0.3-metre path shifts the reading by 3 nanometres. The vacuum the light demands removes that problem for free. The sensing figure is realistic.

### Heat: where the uncorrected numbers are enormous

A silicon wafer weighs 128 grams and takes 90 joules to warm by one degree. The 1.5 watts that reach it for 16.4 seconds deposit 25 joules. If nothing carried that heat away, the wafer would warm by 0.27 of a degree and, left free, grow by about 210 nanometres across its width: some 240 times the overlay target. A real wafer is clamped and cooled, so this is a ceiling, not a prediction. But it shows the scale of what the cold plates and the model of section 06 are there to remove, and it is the size of ratio the conjecture asks for.

The mirrors face the same arithmetic. With 500 watts at the doorway, and four mirrors and the mask on the way at 70 percent each, at most about 84 watts reach the first projection mirror and it absorbs about 25. Suppose its glass, a tenth of a metre thick, expands by 30 billionths of its size per degree, a typical ceiling for the special glasses used. Warming it by one degree moves the surface by 3 nanometres, sixty times the 50-picometre shape error. A patent held by Zeiss and ASML simulates mirrors warming by half a degree to a few degrees, and describes the way out: glass chosen so that it neither expands nor contracts at the mirror’s working temperature, and a heater to hold the mirror there [US 10,031,423] [a patent: design intent, not what ships].

*(figure: What heat would do if nothing corrected it — Two upper bounds computed in this section, against the targets they threaten. Targets are vendor figures [REPORTED: Zeiss 2021; ASML 2023]. The uncorrected values are this dossier’s estimates under stated assumptions [OPEN-CAVEATED]: a free wafer keeping all the heat of one exposure pass, and a mirror 0.1 m thick warming by one degree with an expansion of 30 parts per billion per degree. Real machines never reach either; the gap is what cooling, material choice and correction remove.)*

> **OPEN-CAVEATED** — **Verified within a stated scope:** every sum in this section is a declared check, recomputed by the console above. The inputs are a mix of vendor figures and this dossier's own assumptions: that the time a machine spends not exposing is the same at both doses, the width of the slit, a mirror's thickness and expansion, a red-laser interferometer, a wafer warming evenly with nothing removing heat. So each conclusion has the form “this number is the size physics allows”, never “this number is right”. Closing the caveats is bounded work: replace each assumption with the published value. Claims `K1` to `K5` in the ledger; the engineers' own figures quoted in sections 05 and 06 are `K6`, reported. This section was added after the adversarial review and has not yet been through one.

### Two numbers that do not fit comfortably

The same arithmetic flags two things. First, the lamp. In 2019, by ASML's figures, 21.5 kilowatts of laser light gave 250 watts, with 19 percent of the plasma's useful light reaching the doorway [Fomenkov ’19]. At those efficiencies 600 watts would need about 52 kilowatts on the droplets. TRUMPF describes its laser as reaching up to 40 [TRUMPF]. So either the laser has grown, or the share that reaches the doorway has risen to 25 percent or more, or the plasma converts more of the laser light than it did. For 1,000 watts the squeeze is tighter: about 86 kilowatts at 2019 efficiencies, or 42 if conversion reaches 8 percent and collection 30. For 2,000 watts, even conversion at the 9 percent ceiling of section 03 and collection of 35 percent would need more than 60 kilowatts. And doubling the pulse rate means the droplets must fly twice as fast to stay the same distance apart.

Second, the number of mirrors in the High-NA optics, often given as eight. By section 03's arithmetic, a High-NA machine rated at 175 wafers an hour at 50 mJ/cm² delivers 2.0 watts to the wafer. If its lamp is of the 600-watt class, that is 0.33 percent of the lamp's power, or 0.25 percent at the 135 wafers an hour ASML reported at acceptance. The older design delivers 0.30. Shares averaged over time also depend on how much of the time each machine spends exposing, so the comparison is loose. Even so, two extra mirrors would cost half the light. Either the count is six, or the lamp is stronger than assumed, or the loss is recovered somewhere this dossier cannot see.

> **OPEN-UNVERIFIED** — **Honest label:** these two are tensions, not findings. Each hinges on facts this dossier does not have: the laser power actually delivered to the droplets today, the High-NA machine's source power, and the real layout of its optics. They are claims `K7` and `K8` in the ledger and open challenges: **the first person to settle either from a primary source gets named credit in the next version.**

*Where the sources ran out, the numbers still had to obey arithmetic. Most do. Two are worth a second look.*

## 09 TOWARD A BLUEPRINT: WHAT EACH PART MUST DO

Could someone build this machine from this page? No. But a builder's first document is not a drawing. It is a list: for the machine to meet its specification, what must each part achieve? Engineers call that list a requirements tree (A requirements tree starts from what the whole machine must do and divides it, branch by branch, into what each part must do. It is written before anything is designed, and every later design decision is checked against it. It says what is needed, not how to achieve it.). This section starts one, using only physics and the published specifications. It is this dossier's own reference design: one self-consistent way to meet the numbers. It is not ASML's budget, which is not public.

**Chapter 2 begins here, in draft.** On 9 December 2026 the author directed that the blueprint become its own chapter, one machine at a time: first a machine for 17 nm lines, kept open until it is a proposed blueprint that engineers can build against and report back on; then a chapter for 13 nm; then one for 8 nm. Chapter 1, the account of how ASML's machine works (sections 01 to 08 and 11 to 13), has not been released, so the two still share this page. Sections 09 and 10 are the draft of Chapter 2, and its working document is `blueprint/BLUEPRINT.md` in the repository. A proposed blueprint is not a verified one. It is a complete, self-consistent design in which every number wears its label, and every unverified number names the test on hardware that would confirm it or kill it.

### The method: share the error out

Take the overlay target of 0.9 nm. Many separate things can move the printed image: the wafer table, the mask table, the reading of the alignment marks, the placing of the mask's image, heat in the wafer, heat in the mask, distortion in the mirrors, drift of the frame everything is measured against, the clamp under the wafer, and the height of the mask. Independent errors add as squares. Give these ten equal shares and each may contribute 0.28 nm. The equal split is arbitrary, and a real budget gives most room to whatever is hardest. But it sets the scale, and each share can be turned into a demand on one part.

### The tables

The wafer table's share is 0.28 nm. The mask is four times larger than its image, so the mask table gets 1.1 nm. The one requirement published for a prototype stage, 1.1 nm against 0.37 achieved [van Schoot ’17], is of that size; which stage it was, this dossier could not read.

What does 0.28 nm ask of a control loop? Take the engineers' own example: a 20-kilogram table under a 300-cycle-a-second loop [Heertjes ’20]. Such a loop holds the table like a spring of some tens of newtons per micrometre: 71 by the simple formula, 22 in the controller simulated below. A stray force of 0.02 newtons, the weight of two grams, then moves it by 0.28 to 0.9 nm until the loop's slow correction catches up. So no cable or cooling hose may tug on the fine table, and that is what the coarse table underneath is for: it carries the hoses and follows closely enough that nothing pulls.

How well must the motors be told in advance what to do? This dossier simulated the loop through one scan: the table accelerates to 0.3 metres a second and must then hold its place while the slit passes. With feedback alone the table lags by 8 micrometres. With the force commanded in advance, right to a part in a thousand but arriving one sample late, it lags by 104 nanometres and takes 30 thousandths of a second to settle. Sent one sample early, 8 nanometres and 16. Right to a part in ten thousand as well, 0.8 nanometres and 3.8, close to the 3.9 the engineers report [Heertjes ’20]. Once every transient has died away the simulated table holds 0.04 nm of steady error and 0.08 nm of blur. An earlier version gave 0.2 nm, read too soon after the settling threshold was crossed. An earlier version of this section estimated by hand that a part in a thousand and two thousandths of a second would do; the simulation shows that was optimistic. The time is there, though: at 170 wafers an hour each field has 221 thousandths of a second, of which 117 expose and 50 stop and restart the table, leaving 54 for settling and for each field's part of the wafer swap together; the throughput sum further down leaves 16 for settling. The derived demand: know the table's response to between a part in a thousand and a part in ten thousand, and time the command to better than one sample.

That simulation treated the table as a rigid block. Real tables ring. A second simulation joins two masses by a spring, pushes one and reads the position of the other, which is the hard case, and gives the pair a resonance at a chosen frequency with one percent damping. With the resonance at 1,000 cycles a second, the 300-cycle loop of the first simulation survives with two additions: a narrow filter that takes the resonance out of the loop, and a term in the advance command that allows for the spring. With both, the margin against instability is 28 degrees, against 31 for a rigid table, and the table settles in 17 thousandths of a second, or 4 with its mass known to a part in ten thousand, much as a rigid one does. Without the spring term the table rings after every ramp and the blur rises above 0.5 nm. The filter is the fragile part: if the resonance sits 3 percent above where the filter expects it, the margin falls to 1 degree. A first version of this paragraph concluded that no resonance may sit below 2,000 cycles a second; a referee showed that the case which disproves that had not been run. With the resonance at 500 the loop must slow to 100, settling takes more than a third of a second, and the machine would fall to about 65 wafers an hour. The mask table, moving four times as fast with four times the acceleration but allowed four times the error, comes out the same in this model; what makes it harder in practice, a 600-newton motor and its heat, is not in the model. The second simulation also corrected the first. Against a smooth plan rather than a sampled one, the command must lead by a sample and a half, not one. At one sample the lag is 70 nanometres, because a force held for a sample arrives on average half a sample late, 25 millionths of a second, and during the ramp that is worth eight times the error in the mass. The derived demand: every resonance the position sensor can see must be known to a percent or two, wherever the table is, and none may sit as low as 500 cycles a second. Claim `E4`.

### The floor and the frame

A very good factory floor still shakes, at about 3 micrometres a second (an assumed standard grade). At 10 cycles a second that is a motion of 49 nanometres. The engineers describe air mounts tuned to half a cycle a second [Heertjes ’20]. Such a mount passes one four-hundredth of a 10-cycle vibration: 0.12 nm. So the mount they describe is about what the budget needs.

Every position is measured against a frame. For the frame's share, half a metre of it may change by 0.28 nm, six parts in ten billion. A glass-ceramic that expands 20 billionths per degree must then hold its temperature to 28 thousandths of a degree. Aluminium would need 25 millionths. So the frame must be made of something that barely expands, or be re-measured often, or both.

### The mask's height

This demand is special to EUV. The light strikes the mask at six degrees. If the mask's surface sits too high or too low, the reflected image moves sideways, by 2.6 percent of the height error once the optics have shrunk it. A share of 0.28 nm then allows a height error of 11 nanometres, across a mask more than ten centimetres wide. A grain of dust behind the mask, or a clamp that bends it, moves the pattern on every chip. The High-NA design is gentler: a smaller angle and eight-fold shrinking give 1.2 percent, and 19 nanometres for its tighter target of 0.7 nm.

### The mirrors' aim

A mirror that tilts moves the image. By how much depends on the design, so this dossier traced rays through a published one: a six-mirror design from a patent filed in 1999 by Hudyma at Lawrence Livermore National Laboratory, with a numerical aperture of 0.25 [US 6,033,079]. The dossier's own ray-tracing code, written for the purpose, reproduces what the patent states: a four-fold reduction, the stated aperture, and a design error between 0.16 and 0.39 nm. In that design, a tilt of one billionth of a radian moves the image by 0.25 to 0.97 nm, depending on the mirror. For all six to stay inside one 0.28 nm share together, each may tilt by 0.21 billionths of a radian and shift sideways by 0.14 nm. Zeiss says its mirror tilts are controlled to below a billionth of a radian, and offers a picture: a laser bounced off the mirror would hit a golf ball on the Moon [Zeiss ’22]. A golf ball at that distance is 0.11 billionths of a radian. The traced design is an older, lower-aperture relative of the production optics, not the production design; its largest mirror is cut from a shape 0.72 metres across.

Lines 13 nanometres wide need an aperture of 0.33, not 0.25. Opened up to 0.33, the same design's error grows from 0.27 to 0.92 nm. The error is not the real obstacle. Geometry is. At the patent's 0.25 the tightest gap between a beam and a mirror it must miss is a clear 7.5 millimetres. At 0.30 the beam travelling from the fourth mirror to the fifth cuts into the sixth mirror by 11 millimetres, and at 0.33 by 27. The old layout cannot simply be opened up; a wider aperture needs a different arrangement of mirrors. A first attempt by this dossier to re-shape the mirrors alone changed little. A later Zeiss patent tabulates a design at 0.30 [US 7,375,798]. Its published text is scrambled, so this dossier rebuilt the layout from the numbers and let the image be the judge, since a wrong table cannot focus. Two corrupt entries, one exponent and one sign, were found that way. The recovered design shrinks the mask four-fold to six decimal places, sends its light straight down onto the wafer, and has an aperture of 0.2965. After a refocus of about a micrometre its error is 0.21 to 0.25 nm across the middle of its field, and the mirror sizes computed from it match the patent's own column to a millimetre. It is 0.97 metres from mask to wafer, and its largest mirror is cut from a shape 0.61 metres across.

### The wafer's heat, field by field

Section 08 took the wafer as a whole. Now take one field. A dose of 30 mJ/cm² warms the silicon under it, 775 micrometres thick, by 0.24 of a degree; the heat spreads through that thickness in about 7 thousandths of a second, about as long as the slit takes to pass. Left free, a field 26 millimetres wide would grow by 16 nanometres. Its share is 0.28. So cooling and correction together must cut the effect 56-fold. The engineers' own two figures, tenfold and sixfold, multiply to 60. The agreement may be luck: the equal split is arbitrary, a real wafer is clamped, and the lamp's infrared is left out.

Can the clamp underneath take the heat away in time? No. Gas between wafer and clamp conducts heat, at an assumed 300 to 1,000 watts per square metre per degree, and at that rate the wafer cools over 1.3 to 4 seconds. A field is exposed in 0.117 seconds, in which the clamp removes between 3 and 9 percent of the heat. Sideways, heat travels only 6 millimetres in that time, a quarter of the field's width. So within a field the heat stays where it lands, and it must be taken from above. That is what the engineers' cold plates do. A plate a tenth of a millimetre above the wafer, with hydrogen in the gap, conducts about 1,800 watts per square metre per degree (the gas conductivity is assumed). With plates 10 millimetres long before and after the slit, each point spends 67 thousandths of a second under them, and plates 2.5 degrees colder than the wafer carry away the whole dose. To cut the distortion tenfold, the cooling must match the dose to a tenth: the plates' temperature to a quarter of a degree, switched in step with the light. The derived demand is a cooling plate whose effect is known to a few percent, and a model for the rest.

That sizing was done by hand, and a simulation changes it. This dossier modelled one field as a thin silicon plate, heated by the moving slit, tied to its clamp by a sideways stiffness (assumed, over a hundredfold range), with the rest of the wafer cold around it, and asked how far each point has moved at the moment it is exposed. Without cooling the answer is 3 to 6 nanometres for a soft to middling clamp, and 1 for the stiffest tried, not the 16 of the free-field estimate above: the cold wafer around the field holds it back, and at the moment of exposure only the part already scanned is warm. That is about 11 to 20 times the share, so the reduction needed is of that size rather than 56, and the earlier match to the engineers' factor of sixty was the luck it was said it might be. The simulation also shows why the plates must hug the slit. The plate ahead chills the wafer by 0.12 of a degree before the light warms it, and the one behind chills it again afterwards; the cold patch in front and the warm patch behind push the exposed strip the same way. With the 10-millimetre plates sized above, the movement falls only twofold, to 1.5 nm. Halving their length and doubling their chill gives 0.9. At 2.5 millimetres and 10 degrees it is 0.5, a sixfold cut. The engineers' tenfold would need plates shorter still, or a geometry this model does not have. Matching the cooling to the dose, which the hand estimate made the main demand, matters little within one field: at 90 percent the result is the same. What remains is smooth. Correcting each field with the six usual terms leaves 0.3 nm with the shortest plates, the size of the share, and a correction with cubic terms leaves 0.15 to 0.3 in every case, cooled or not. So the derived demand changes: plates only a few millimetres long and correspondingly colder, and a model that predicts the smooth part to about a tenth. Two cautions from the referee pass. These runs pair a dose of 30 mJ/cm² with 0.3 metres a second, more light than section 08 allows at that speed; at the 20 that belongs with it, every figure here is a third smaller. And the plates were sized as if the hydrogen between plate and wafer conducted heat like an ordinary gas. At the machine's 5 pascals it does not: molecules cross the tenth-of-a-millimetre gap without meeting one another, and the gap then carries about 22 watts per square metre per degree, not 1,800. For the plates to work as sized, the gas under them would have to be held at several hundred pascals or more: the third referee's estimate is about 900 watts per square metre per degree at 400 pascals, with 1,800 reached only as the limit at high pressure. That local gas supply, its leak into the vacuum and its absorption of the light are not designed here. Claim `E5`.

### Sharpness, focus and dose

Vibration too fast to steer blurs the image. A blur of 3.9 percent of the distance between lines costs 3 percent of the contrast (the 3 percent is this dossier's allowance). That is 1.0 nm for the NXE's finest lines and 0.62 nm for the High-NA machine's: the newer tables must be steadier while accelerating harder.

For focus, take a quarter of the depth of focus as the allowance and share it among six contributors. Each gets about 13 nanometres in the NXE and under 5 in the High-NA machine. The wafer's surface, the table beneath it and the sensor that maps it must each be good to a few nanometres over every field.

For dose, section 08 found 250 to 330 pulses on each point. If the slit had sharp edges, one pulse more or fewer would change the dose by 0.3 to 0.4 percent, nearly the whole half-percent allowance. So the light in the slit must fade in and out gradually along the scan, so that the first and last pulses count for little. Pulse arithmetic alone sets a demand on the illuminator.

### The mirrors' temperature

Low-expansion glass has one temperature at which it does not expand at all. Near it, the expansion grows by about 1.6 billionths per degree for each degree away (an assumed typical value). Hold a mirror within a tenth of a degree of that point, and a one-degree difference across a tenth of a metre of glass moves the surface by 16 picometres, inside the 50 allowed. The patent of section 08 has different mirrors warming by different amounts, and gives each its own zero-expansion temperature [US 10,031,423]. The traced design adds a number for the mirror as a whole: if one mirror's curvature changes by a part in a billion, the image moves by up to 0.13 nm, so for all six to share 0.28 nm each must hold its shape to about 2 parts in a billion. The derived demand: glass matched to each mirror's working temperature to about a tenth of a degree, and a heater to keep it there.

*(figure: What each part must hold, from a 0.9 nm target — Four of the requirements derived in this section, on one logarithmic axis. An overlay target of 0.9 nm [REPORTED: ASML 2023] shared equally among ten error sources gives 0.28 nm each; that share allows 11 nm of mask height error and requires field heating to be cut 56-fold by the first hand estimate (11- to 20-fold by this dossier’s later simulation) and floor vibration 400-fold. The allocation and the inputs are this dossier’s own [OPEN-CAVEATED]; none of these is a published ASML requirement.)*

> **OPEN-CAVEATED** — **Verified within a stated scope:** each number above follows from its stated inputs and is recomputed by the console. The scope is narrow. The split into ten equal shares, the 1999 design standing in for the production optics, the 3 percent contrast allowance, the quarter of the depth of focus and the floor grade are this dossier's choices, and a different choice moves each answer in proportion. These are requirements a machine could be built to, claims `B1` to `B9` in the ledger. They are not ASML's requirements.

> **OPEN-UNVERIFIED** — **Honest label:** we conjecture that ASML's real budget is of this scale. Five published figures sit where this tree puts them: a 1.1 nm stage requirement, settling in a few thousandths of a second, half-cycle air mounts, a large cut in wafer heating (sixty-fold in the engineers' figures, though this dossier's later simulation asks for 11 to 20), and a tenth of a billionth of a radian in mirror aim. All five are vendor figures, and with five free choices in the tree, agreement in scale is weak evidence. Claim `B0`, an open challenge: **the first person to check any branch against a published budget gets named credit in the next version.** This section has since been through a second adversarial review; its 25 findings are in the audit trail.

### The first rung: a 17-nanometre machine

At the author's direction the blueprint climbs in rungs: lines of 17 nanometres first, then 13, then 8. The first rung uses the traced six-mirror design at an aperture of 0.25. That prints 17 nm lines at the same difficulty factor, a k1 of 0.32, at which today's machines print 13. Its light comes from the one source whose operating point is published in full: 250 watts.

What that source demands can be read off its own numbers. Each droplet is 72 billionths of a gram of tin, about 3.7 × 10¹⁴ atoms, and is hit with 0.43 joules: 7 thousand electron-volts for every atom, far more than it takes to strip and heat them. Each atom gives back about five useful photons. Nearly all of the 21.5 kilowatts ends as heat inside the source and must be carried away. The harder demand is cleanliness. The collecting mirror has an area of about a third of a square metre. A layer of tin one nanometre thick on it weighs 2.4 milligrams, eight millionths of the 310 grams fired past it each day. ASML reports losing 0.15 percent of reflectivity per billion pulses, which is about 0.65 percent a day [Fomenkov ’19]. So whatever keeps tin off that mirror must stop all but a few parts in a million.

Measurement on this rung is not limited by light. Reading an alignment mark to a third of a 0.28 nm share means finding the phase of a 1.6-micrometre signal (an assumed mark) to one part in 17,000. That takes about 7 million detected photons, a trivial amount for a small laser. The limits are steady errors: a mark distorted by processing, a sensor that drifts. Focus is roomier than at higher apertures: 22 nanometres for each of six contributors. The mask's height share is 16 nanometres, because this design lights the mask at four degrees, not six.

Could the overlay target be loosened on this rung? A little. An earlier version of this section applied a rule of thumb, overlay of a fifth of the line width, and got 3.4 nm for 17 nm lines. A referee pointed out that the rule describes the finished chip, not the machine's own share: the same rule gives 2.6 nm at 13 nm lines, where the machine is in fact held to 0.9. Scaled like for like, the target for 17 nm lines is 1.2 nm, a third looser. This dossier keeps 0.9.

The machine's inside is thin hydrogen, and three sums say why it has to be so carefully kept. At 5 pascals a hydrogen molecule travels about 2 millimetres between collisions, so the gas can be made to flow as a curtain that sweeps dirt away from the mirrors; over 5 metres of path it absorbs about 3 percent of the light (the absorption strength is assumed). The dirt matters because the mirrors are so easily spoiled: at a stray-vapour pressure of a ten-millionth of a pascal, a mirror would collect a full layer of oily molecules in under two hours if every one stuck. And the mask is the most exposed part. A speck 50 nanometres across on the mask prints at 12.5, comparable to the lines, on every chip. A protective membrane would catch it, at the cost of 19 percent of the light.

The mask also heats. To put 1.5 watts on the wafer, about 38 watts must strike a mask half-covered with absorbing pattern, and 25 of them stay in it. The mask's glass plate would warm by a tenth of a degree every second if nothing cooled it. The fourth referee pass found this count too high: the 1.5 watts is the figure for a clear mask and should not be held fixed while half the mask is covered. Counted that way the mask absorbs 11 to 18 watts and warms by 0.04 to 0.07 of a degree a second. The conclusion does not change. With glass that expands 5 billionths per degree (assumed), each degree moves the image 0.13 nm at the wafer, so a few degrees would use the whole share. The mask needs a cooled clamp and a correction that follows its temperature, as the engineers describe.

Do the pieces add up to the right speed? Put the numbers of this section together for the 2019 machine: 35 millimetres of scan at 0.3 metres a second, 50 thousandths of a second to turn around, 16 to settle, 96 fields, and 3.6 seconds to swap wafers. That gives 170 wafers an hour at 20 mJ/cm², ASML's figure, and 141 at 30, within 5 percent of its 135. The wafer-swap time is the one number chosen to fit; it comes out between 2 and 5 seconds depending on how fast the table settles, which is a believable range.

Do the pieces add up to the right overlay? Not yet, and it is worth being exact about how far short the sum falls. Of the ten shares, three have a simulated value: the wafer table at 0.04 to 0.09 nm once settled, the mask table at 0.02 to 0.04, and the wafer's heat at 0.30 with short cooling plates and the usual per-field correction. The other seven (two alignments, the mask's heat, the mirrors' steadiness, the frame, the clamp and the mask's height) are still only allowances of 0.28 each. A sum made of seven allowances and three results cannot miss by much, so it is not evidence that the budget closes: it comes to 0.82 nm against 0.9 if the ten are independent, and 2.4 if they simply add. The referee pass found a second flaw. The mirrors' share had been spent three times over, once each on tilt, sideways position and curvature. Split among the three, each mirror must hold its tilt to 0.12 billionths of a radian, its position to 0.08 nm and its curvature to 1.1 parts in a billion. The lower rungs are easier, but by less than an earlier version of this section said: scaling the machine's own figure with the line width gives 1.2 nm for 17 nm lines and 1.0 for 14.4, looser by 1.3 and 1.1 times, not fourfold. Claim `E6`.

Could the remaining allowances be given sizes by hand? This dossier tried, and a third referee pass took most of the attempt apart. For the mirrors' steadiness it estimated how a shaking floor reaches the frame that carries the sensors, and concluded that the mirror servos would need about 190 cycles a second. That figure is withdrawn: four fifths of the shaking in the estimate came from one band on the air mounts' own resonance, a servo with the integral action used elsewhere in this dossier would follow it about ten times better, and the frame's own bending, flow noise and the tables' reaction forces were left out. The term is not sized. For the mask's heat it estimated 6 watts absorbed and gas at 60 pascals behind the mask to hold it within a degree. That is withdrawn too: another section of this dossier puts the absorbed power at 25 watts, and even 6 watts crossing 6 millimetres of glass would set up a difference of 1.3 degrees between the mask's faces, whatever the gas. A later count puts that heat on the pattern area alone, not the whole plate, which makes it 2.1 degrees. What is expected to survive: left uncooled the mask would warm by tens of degrees an hour, so it must be cooled through its back, and the design of that is open. Alignment keeps its diagnosis. Finding a mark to a tenth of a nanometre takes under four million photons, about a microsecond of a microwatt of red light, so light is not what limits it. The processing that skews the marks is, and nothing here models that. Claim `E7`.

Does the first rung print its lines at all? A first estimate of the image says yes, on conditions. The estimate treats the mask as a thin stencil and leaves out the resist. Lit evenly, the optics give 17 nm lines a contrast of only 0.14: the two beams that carry the pattern cannot both get through the aperture. Lit from two opposite sides at a steep angle, the contrast is 0.88, and 0.81 after the 8.5 percent haze and the table's blur. On the measure resist chemists use, the steepness of the image at the line's edge, where 2 is comfortable and 1.5 poor, that is 2.5. So the design needs an illuminator that can put its light into two poles. The estimate also shows that errors in the wavefront move the printed lines, by an amount that depends on the pattern. With random smooth errors of 0.49 nm the lines moved 0.9 nm on average; with 0.20 nm, 0.34. Those figures depend on the kind of error assumed, which was invented for the test: with the part that alignment would remove taken out, the second falls to about 0.2. They are sizes, not specifications, and an earlier version of this paragraph was wrong to turn them into a mirror tolerance. The referee pass drew a harder point from them. The traced design is not perfect even on paper: its own residual error is 0.16 to 0.39 nm across the field, before any mirror is made. By the same scaling that alone would move lines by several tenths of a nanometre. A fixed, known shift can be corrected on the mask, but this dossier has not shown that it can be corrected well enough, and the overlay budget has no term for what is left. We conjecture that a better-corrected design than this one of 1999 is needed. An attempt to make one, by letting a computer adjust every mirror's shape and every spacing from the patent's values, improved the average error over the full 2 mm strip only from 0.27 to 0.17 nm, with 0.31 left at the strip's edges. The search was stopped at a fixed number of steps, not because it had finished. The first run of that attempt reported a far better answer, and it was false: the program had fitted the few rays it was given and let the wavefront run wild between them, which a second, independent ray tracer caught. An earlier version of this paragraph went on to call a well-corrected prescription a wall for this dossier. The fourth referee showed that does not follow, and a check bears the referee out. The same search, asked to correct a strip 1 mm wide instead of 2, reaches 0.04 to 0.10 nm across it, 0.06 on average, confirmed on rays the search never saw and by the second ray tracer. At 1.5 mm it reaches 0.05 to 0.21 nm. At 2 mm it does not get there. So what was called a wall is a trade: a narrower strip of light for a sharper image. If the illuminator cannot squeeze its light into the narrower strip, the wafer must move at half the speed. That cost is not counted in the throughput, and the new prescription has not been toleranced. Claim `D7`. A square one line-width on a side receives about 3,900 photons at 20 mJ/cm². Claim `E8`.

The illuminator, in outline. Published designs work the same way. A mirror behind the plasma gathers light over a wide angle and reflects about half of what reaches it [Cymer ’11] to a small opening, the doorway used throughout this dossier. Behind the doorway a mirror made of many small facets cuts the beam into channels. A second faceted mirror, placed so that a facet's position fixes the angle at which its light reaches the mask, lays every channel over the same strip of the mask, which averages out the unevenness of the source. If the first facets can be tilted one by one, each channel can be steered to a chosen facet of the second mirror [US 9,915,875], and the light can be gathered into two poles by steering, not by blocking. ASML reports that its own illuminator does this down to a fifth of the aperture without losing light [ASML ’19 (JPST)]. Is there room in principle? Optics cannot shrink the product of a beam's area and its spread of angles. The two poles of the first estimate accept 1.4 mm² steradian. A plasma 0.2 mm across, gathered over 5 steradians, has 0.16 and would fit nine times over; one 0.6 mm across would only just fit. The plasma's size is assumed here, so the test is necessary, not sufficient. The layout adopted is the one stated for real machines by a physicist outside the makers: two faceted mirrors and two more, four in all [Shintake ’24]. Counting reflections at typical published reflectivities then gives 1.2 to 1.8 percent from doorway to wafer. The published throughputs imply that only 0.5 to 0.64 percent arrives. Colour and hydrogen would explain a factor of 1.2 to 1.3. A factor of 1.4 to 3 is left, and this dossier cannot say where it goes; candidates it cannot source include gaps between facets, light trimmed at the slit for evenness, and protective membranes. So the design's light budget does not close. As a working value it takes half a percent, on the conjecture that a machine of the stated layout would lose what the real ones lose. Claim `G4`.

The last allowances, taken in turn; none of this is a result. The frame that carries the sensors: half a metre of glass-ceramic would move 0.05 nm for a change of five thousandths of a degree, and the same length of aluminium 11.5 nm for a single thousandth, so the frame's material, and how steadily its temperature is held between one alignment and the next, decide this term. Neither is designed here. Aligning the mask: an error there counts one quarter at the wafer. The clamp: a wafer bent to a slope stretches its top surface by half its thickness times that slope, so one share allows 0.73 millionths of a radian, which would mean the pimples the wafer rests on matching in height to 3.7 nm over 5 mm, unless the error repeats from layer to layer. The mask's height: one share allows 16 nm. Wafer alignment: one share, limited by the marks and not by the sensor. Where does that leave the budget? Three terms come from simulation: the two tables at 0.19 nm each, read at the moment the throughput sum lets exposure begin (the smaller figures given above are reached only some 25 thousandths of a second later), and the wafer's heat at 0.30, which itself depends on a cooling hood not yet designed. The other eight are allowances. With those at 0.28 each the total is 0.90 nm: the target itself, with no margin, before any shift from wavefront error is counted. The overlay budget does not close. Claim `E9`.

How well must the six mirrors of that narrow-strip design be held? Each mirror was moved in the ray tracer, one motion at a time: tilted, shifted sideways, shifted along the axis, and changed in curvature. Three tests came first. No motion adds no error. Half the motion adds half the error. And moving all six mirrors together moves the image by exactly what a rigid fourfold-reducing system must, three quarters of the motion. The answer has two parts. Sharpness is forgiving: a mirror can drift sideways by 9 to 135 nm, or tilt by 8 to 400 billionths of a radian, before it adds its share of 0.01 nm to the wavefront error. Position is not. The last mirror moves the image 1.8 nm for every nanometre it shifts sideways. If all the mirrors' motions together may use one overlay share, 0.28 nm, between calibrations, each mirror must hold its sideways position to between 0.03 and 0.5 nm and its tilt to between 0.06 and 0.23 billionths of a radian. So what the mirrors' mounts must achieve is set by overlay, not by sharpness, and is about a hundred to a thousand times tighter. These are sensitivities of one design, one motion at a time; no mount or sensor that achieves them is designed here. Narrowing the strip need not cost light. The wafer's dose depends on the power and the scan speed, not on the strip's width, and the plasma's light would still fit into the narrower strip four and a half times over. It does halve the number of flashes each point receives, to about 170. Claim `D8`.

The image estimate above took the mask to be a thin stencil. It is not. The pattern is a layer of absorber 60 nanometres thick [Thakare ’23] on top of a mirror built from 40 pairs of thin films under a protective cap [US 12,038,685], lit at an angle. A first correction, which let each beam travel between two passes of a thin absorber, has been replaced by a rigorous calculation: Maxwell's equations solved for the periodic absorber, with the mirror's films treated exactly. Before any image was computed from it, the calculation had to pass four tests, and a fifth was added after the fourth referee pass. The bare mirror reflects 74 percent, as an ideal coating should. A plain absorber film matches the textbook thin-film formula to nine decimal places. A lossless test pattern returns all its light. And the answer stops changing as more diffracted beams are added. The referee objected that none of the four tests how the pattern couples one beam into another against an independent answer. The fifth does: a faint test pattern must scatter light as the first-order theory of weak scattering says, and it does, to one part in ten thousand. Separately, a plain 60 nm tantalum film on the mirror returns 1.25 percent of the mirror's light with a phase of 155 degrees, against published figures of about 1.3 percent and 156 degrees [Thakare ’23]. That checks the film arithmetic and the optical constants, not the pattern calculation, and the published figures may be defined differently. With poles filling a fifth of the aperture, the first rung, lit at 4 degrees, has a steepness of 2.2; with poles matched to the pattern, 2.6. The printed lines are displaced by 2 nm, a fixed amount for a given pattern, of the kind mask makers correct, though it changes with the pattern's spacing and the budget has no term for what correction leaves behind. The earlier, simpler estimate agrees with the rigorous one in contrast to within a twentieth at 4 and 6 degrees, but not in displacement, where it gave 1.1 nm against 2.0. At 9.3 degrees, the angle of the recovered second-rung design, it was too kind. There the steeper of the two poles meets the mask at nearly 13 degrees. On a mask whose mirror is made for 6 degrees, that mirror reflects poorly at such an angle, the pole's main beam returns about six times weaker than the other pole's, and lines of 14.4 nm have a steepness of only 1.8 to 2.0, and 13 nm lines 0.8 to 1.3. An earlier version of this paragraph concluded that the second rung's difficulty was the mask angle. The fourth referee pointed out that the calculation had used the wrong mask. A machine lit at 9.3 degrees would use a mirror whose films are about 1 percent thicker, which reflects 70 percent or more at every angle the poles use. With that mirror the same lines have 2.1 to 2.3 and 1.2 to 1.9, close to what 6 degrees gives (2.2 to 2.5 and 1.3 to 2.0). So the earlier conclusion is withdrawn. In this calculation 13 nm lines reach only about 1.3 with the broad poles at either angle, and need poles matched to the pattern. We conjecture that the mask angle does not by itself rule out the second rung; shadowing in the other direction, patterns other than lines and the second polarisation are not computed. Claim `E12`. The calculation covers one polarisation, which the referee estimates flatters contrast by 4 to 7 percent, an ideal coating, best focus and one pattern. Sampling the light source four times more finely moves the steepness by 0.04 to 0.06. Claim `E10`.

Focus next. The same calculation was carried through focus, after two exact cases confirmed the method: a pair of beams placed evenly about the centre of the aperture gives an image that does not change with focus at all, and an off-centre pair slides the image sideways by exactly the focus error times the tangent of its mean angle. For the first rung the image stays comfortably steep, above 2, over a range of 290 nm of focus with matched poles and 150 nm with poles filling a fifth of the aperture. The textbook estimate for this aperture is 216 nm. The second range is fragile. Those poles reach only 2.16 in perfect focus, so the range is 200 nm if the bar is set at 1.9 and 90 nm if it is set at 2.1. For the lines the poles are matched to, the pattern slides sideways by half a thousandth of a nanometre for each nanometre of focus error. Wider lines printed with the same poles slide by 1.5 to 4.6 thousandths, which at 60 nm of focus error is 0.09 to 0.28 nm, as much as a whole overlay share. So focus errors do feed overlay, and the overlay budget has no term for it. An earlier version of this paragraph said they did not; the fourth referee caught it. ASML reports focus control of under 60 nm for its production machines of 2018 [ASML ’18 (workshop)], a figure for a whole machine with a different aperture. The earlier version also set the computed ranges against that figure and called focus unlikely to be the tightest constraint. That comparison is withdrawn, because the ranges describe an ideal image only: the optics are taken as perfect, there is one polarisation, there is no resist, and there is one pattern. What uses up the range in a real machine, how flat the wafer sits, how well its height is measured and how flat the mask is, is not sourced here; an error in the mask's height counts one sixteenth at the wafer. Claim `E11`.

Three things were missing from these images: the second polarisation, the lens's own errors, and the resist. All three are now in. The mask calculation was extended to light polarised the other way and had to pass four more tests first, among them a plain film against the textbook formula and a faint pattern against the theory of weak scattering, which for this polarisation predicts a quite different strength and was matched to one part in two thousand. The source's light is unpolarised, half of each kind. With both, the first rung's steepness is 2.46 with matched poles and 2.08 with the broad ones. Leaving one polarisation out had flattered it by 4 percent. The narrow-strip design's own errors, 0.04 to 0.10 nm, were then carried from the ray tracer into the image. The test for that step: when the ray tracer's image plane is moved by 100 nm, the image must change exactly as the focus calculation says, and it does, to a few parts in a million. The design's errors cost almost nothing in sharpness. The range of focus over which every part of the strip stays above 2 is 250 nm with matched poles, against 270 for perfect optics, and 100 nm with the broad poles. Resist blur is an assumption here, not a design value. A blur of 3 nm multiplies the steepness by 0.86, which leaves 2.11 in focus and a range of 130 nm with matched poles, and nothing above 2 with the broad ones. So the machine is proposed with poles matched to the pattern. That choice serves one line spacing; a real chip layer has several. Claim `E13`.

How good must the optics be as built? Random lens errors were added, four hundred at a time. Sharpness barely notices: at 0.3 nm of error the steepness falls from 2.46 to 2.42 on average. Position does notice. Each nanometre of error moves these lines by 1.7 nm, taking one standard deviation; a closed formula for a single point of the source confirms the trials. That gives two budgets. For sharpness, allow a total of 0.30 nm. The design's own 0.10, six mirrors polished to 0.04 nm each, 0.05 left after alignment, and 0.035 each for drift and heat add up to 0.23, a fifth inside. An error in a mirror's surface counts twice in the light it reflects, so the six mirrors alone make 0.20. At 0.05 nm per mirror the total would be 0.27, too close. For position, that same 0.23 nm left alone would move the pattern by 1.2 nm, more than the whole overlay target. So the proposal has to assume what chip makers do in practice: the fixed part of the shift is measured once for each machine and pattern, and corrected. We conjecture that this works here; it becomes a named test for whoever builds the machine. What cannot be corrected is change: drift, heat, and the error of the instrument that measures the wavefront inside the machine. Held to 0.035, 0.035 and 0.02 nm, they move the pattern by 0.28 nm, one overlay share. The focus budget is simpler. Seven allowances add up to 46 nm: measuring the wafer's height 20, the wafer's flatness on its table within the strip 30, the table's vertical following 15, the mask 1, the mirrors' drift 10, heat 15, and setting best focus 15. That is 36 percent of the 125 nm half-range of the image in space, and 70 percent of the 65 nm left after a 3 nm blur. Each allowance is this dossier's own specification on a part. None is a measured figure, and none is ASML's. Claim `E14`.

Light next, written as a budget a builder can be held to. The earlier sections could not explain a factor of 1.4 to 3 in the light. A proposal cannot leave that as a mystery, so it turns the gap into a requirement. Start from 250 watts at the doorway. Four illuminator mirrors and six projection mirrors at 67 percent each, the mask's clear areas at 65 percent, the mismatch of colour at 80, hydrogen at 97, scattered light at 95, and a tenth held back for dose control leave 0.79 percent. The target at the wafer is 1.3 watts, which is 0.52 percent. So everything else in the illuminator, the gaps between its facets and the light that misses the strip, must pass at least 66 percent. That one number is the specification this budget hands to the illuminator's builder, and it is unverified: nothing public says whether 66 percent is easy or hard. The plasma's light does fit the narrow strip's matched poles, 4.3 times over. With 1.3 watts and a dose of 20 mJ/cm² the wafer moves at 0.25 metres a second and each field takes 234 thousandths of a second. With 4 seconds assumed for exchanging wafers, the machine is expected to print 136 wafers an hour, and 109 at 30 mJ/cm². That is four fifths of the 170 that ASML publishes for its 2019 machine at the same dose [ASML NXE:3400C]. Whether four fifths counts as comparable is the author's call. Claim `G5`.

Dose and line width. Each point of the wafer receives about 200 flashes as the strip passes. If single flashes vary by 1.5 percent, the dose at a point varies by 0.33 percent at three standard deviations. A formula gives that, and twenty thousand simulated exposures agree with it. With 0.2 percent for the meter that measures the light, dose repeats to 0.39 percent against an allowance of 0.5. How much does line width care? For this image, 1 percent more dose widens a 17 nm space by 0.16 nm, which a direct solution of the image confirms. Dose, evenness along the strip and stray light, each at half a percent, with small terms for focus and vibration, add up to 0.15 nm. That is 43 percent of a proposed allowance of 0.34 nm, 2 percent of the line. Balance between the two poles turns out not to matter for the lines they are matched to. Two things sit outside this budget. The mask's own line-width errors, divided by four, belong to the mask maker. And photon counting sets a floor that no machine removes: if a fifth of the light is absorbed, a 17 nm stretch of edge wanders by 0.3 nm. Last, halving the strip leaves the wafer's heating almost unchanged. The worst movement after the usual corrections goes from 0.87 to 0.94 nm without cooling, and from 0.20 to 0.17 nm with short cooling plates. Claim `E15`.

Overlay, redone for this machine. Earlier in this section the roll-up came to 0.90 nm against a target of 0.9, with nothing to spare. Two things have changed. The first is the target. A machine for 17 nm lines is held here to 1.18 nm, the same share of its line width as 0.9 nm is of 13. That is this dossier's choice of target. The second is the list, which now has twelve rows. Three come from simulations in this repository: the two tables at 0.19 nm each and the wafer's heating at 0.20. Two are computed from the image calculation: lens errors that change, 0.28, and focus error sliding lines of other widths, 0.23. Seven are allowances, each a specification handed to a part: mirror drift 0.28, wafer alignment 0.28, mask height 0.27, the wafer's clamp 0.20, mask heating 0.20, frame drift 0.15, and mask alignment 0.10. If the twelve are independent they add up to 0.77 nm, 35 percent inside the target. If they simply add they come to 2.57 nm, more than twice the target. So the budget stands or falls on independence, and 58 percent of it by weight is allowance, not result. Against 0.9 nm the same rows would leave only 15 percent. The mask's own pattern errors, about half a nanometre at the wafer, belong to the mask maker and are not part of a machine-to-machine figure. Claim `E16`.

What measures what. The proposal hangs everything on one frame of low-expansion material that carries the projection mirrors' reference. Both tables are measured against it 20,000 times a second to 0.06 nm. Each mirror is measured against it in six directions to about 0.01 nm. The alignment sensor, the height sensor, and a sensor that reads the image and its wavefront inside the machine are fixed to it. A half-metre frame that expands 20 billionths per degree must then be held to 15 thousandths of a degree between alignments to stay inside its 0.15 nm. These are design choices with numbers attached; none has been modelled against real disturbances. Claim `G6`.

Three heat figures stand behind rows of that budget. The mask is lit about half the time, on its pattern area, and its heat must cross 6.35 mm of glass to a cooled back. That makes the front 1.8 to 3.2 degrees warmer than the back on one count of the light and 6 to 7 on the other. Uncorrected, the edge of the field would move by 0.12 to 0.46 nm, so most of the larger figure has to be predicted and corrected. The wafer needs two cooled plates 2.5 mm long either side of the strip, 5.6 degrees below the wafer's temperature, with gas dense enough between plate and wafer to carry the heat. The mirrors are the hard case. A rough bound, and no more than that, says a warm patch raises a bump of about 0.28 nm per watt in glass that expands one billionth per degree. Against a heat allowance of 0.035 nm of wavefront that leaves room for between 0.06 and 0.6 watts of unbalanced heat, on a mirror that absorbs 1.5 to 6. So heaters are expected to have to fill in wherever the light is not, to within a tenth or better, and the mirror must sit within 0.6 of a degree of the temperature at which its glass stops expanding. That is the tightest thermal requirement in this design, and nothing here shows how to meet it. Claim `H6`.

Where does the lost light turn into heat? A count, not a thermal model. Following 250 watts from the doorway through four illuminator mirrors, the mask and six projection mirrors books every watt: 250 in, 250 absorbed or delivered. But the count delivers 3 to 4.6 watts to the wafer where the throughputs imply 1.2 to 1.6. That is the same missing light as before, and where it is lost decides which parts get hot. Counted forward from the doorway, the first illuminator mirror absorbs 75 to 83 watts, a clear mask 18 to 21, and the first projection mirror about 11. Counted backward from the wafer, those become 20 to 45, 5.5 to 9.5 and 3 to 6. A mask half covered by absorber takes about twice as much and sends half as much on. Two earlier passages had the mask absorbing 6 watts and 25. An earlier version of this paragraph said they sat near the two ends of this bracket, and the fourth referee showed that was false. Both were counts backward from the wafer. They differed in how much of the mask they took to be covered, and the 25 wrongly kept the wafer's light fixed while covering half the mask; counted this paragraph's way it is 11 to 18, and the 25 is superseded. Nor do the two counts bracket every part. They bracket a part only if the missing light is lost somewhere else. If all of it were lost at the first illuminator mirror, in the gaps between its facets for instance, that mirror would absorb 155 to 206 watts. Light outside the useful band, and infrared from the source's laser, also heat the first mirrors and are not counted. No bending of any mirror is estimated. Claim `H5`.

The largest unknown is making and testing the mirrors. The public record shows it has been done, nearly, by more than one group. Nikon built a full-field machine at this rung's aperture of 0.25 and reported its optics' combined error improved to 0.4 nm, printing 32 nm lines on whole wafers [Murakami ’09]. That is a maker's own report, read here only as an abstract, and 0.4 nm is about one and a half times this rung's traced design error of 0.27. On testing, Berkeley's interferometer, which measures with the EUV light itself, has a reference accuracy of 0.04 nm at a small aperture [Naulleau ’99], and it measured a two-mirror optic at an aperture of 0.3 as 0.55 nm in error [Goldberg ’04]. It takes its light from a synchrotron. So the grade for a whole set of mirrors moves from no public route to near: shown within a factor of two, at this aperture, by a second maker.

How the surfaces are shaped is on the public record in outline, and so are the results. The work goes in three passes that fight one another: computer-controlled polishing for the overall shape, an ion beam that removes a few atoms at a time for the last corrections, and a fine polish for smoothness. The difficulty Zeiss describes is improving one without spoiling the others [Lowisch ’07]. Three sizes of error are tracked. Errors of overall shape blur and shift the image. Ripples between a micrometre and a millimetre across scatter light into the picture as haze. Roughness finer than a micrometre throws light out of the beam altogether. In 1998 a United States national laboratory set targets of 0.25, 0.20 and 0.10 nm for the three and reported commercial mirrors at 0.4, 0.22 and 0.14 [Taylor ’98]. In 2007 Zeiss showed one mirror at 0.04, 0.13 and 0.07, with a shape test that repeats to 0.02 nm [Lowisch ’07]. In 2013 a second maker, Zygo in California, reported 0.10 nm of shape error on a steep mirror for an aperture of 0.5, with a test repeating to 0.016 nm [Cummings ’13].

These numbers hang together. A surface with ripples of height s scatters a fraction (4&pi;s/&lambda;)&sup2; of the light. For Zeiss's 0.13 nm that is 1.5 percent a mirror and 8.5 percent over six; its slide says about 8. For Zygo's 0.089 nm it is 0.7 percent, the figure Zygo reports. The makers very likely used this same rule, so the agreement shows only that the numbers are being read here the way their makers read them. Six mirrors each 0.10 nm out of shape would give a combined error of 0.49 nm, close to what Nikon reported and half the 0.96 nm at which an image is conventionally called sharp; at 0.04 nm each the sum is 0.20. The glass matters too. Mirror blanks are made of glass whose thermal expansion passes through zero at a chosen temperature. A Zeiss patent puts the change in expansion at about 1.6 parts in a billion per degree for each degree away from that point, and asks that the point vary by less than 2 degrees through a blank [US 8,870,396]. Taken alone, a mirror that must hold its curvature to 1.9 parts in a billion would then have to sit within about 1.5 degrees of its zero point, which is the same size as the allowed variation in the glass. The units in the excerpt read were ambiguous, so this last sum is a size, not a requirement.

So the grade for making a single mirror moves again, from near to reported as done: two makers have published surfaces of the needed quality and a third a whole set near it, and two have published tests that repeat to a fiftieth of a nanometre with ordinary laser light. These are makers' own slides. And a test that repeats is not yet a test that is right: the absolute accuracy of such a test on a steep, off-centre mirror is the hard part, and none of these sources establishes it. What none of them publishes is the recipe: how much each tool removes, the software that decides where it dwells, the test optics and how they are calibrated, or the sizes of the mirrors shown. That is a wall of a particular kind. Nothing found here points to undiscovered physics; what is missing is unpublished craft, and a builder closes it by polishing and measuring, not by reading.

> **OPEN-UNVERIFIED** — **Honest label:** we conjecture that a machine built to the values in this section — the traced optics, the published 250-watt source, a table and a cooling plate as simulated and sized here — would print 17 nm lines at 140 to 170 wafers an hour, for doses of 30 to 20 mJ/cm². Nothing here has been built or independently checked. Graded by evidence: the optical design is verified on paper; the source is demonstrated, but only by its maker; the table is near published practice; and single mirrors of the needed quality have been reported by their makers, but a full set only near it and the recipe not at all, which is still the largest unknown. Claim `G3` in the ledger.

For the higher rungs the public record thins. A limited search of later patents found no readable six-mirror design at an aperture of 0.33 with an unblocked centre. The nearest is the Zeiss design at 0.30, now recovered and traced as described above. At 0.30, lines of 14.4 nm print at today's difficulty factor of 0.32, and 13 nm lines would need 0.29, which is harder but above the limit of 0.25. For the 8 nm rung, two Zeiss patents describe six-mirror designs at apertures of 0.5 and more, with freely shaped mirrors and a hole through one of them [US 8,208,200] [US 9,013,677]. This dossier's ray tracer handles only mirrors that are symmetric about an axis, and their tables were not reached, so neither of these is checked. An older design that can be checked is traced further down.

The recovered 0.30 design passes the checks the older one failed. No beam is blocked: the tightest gap between a beam and a mirror is 11 millimetres. Its mirrors must each hold their tilt to 0.31 billionths of a radian and their position to 0.14 nm for one overlay share, much as before. It has one drawback this dossier has not analysed. It lights the mask at 9.3 degrees, steeper than the 6 degrees of production machines. That tightens the mask-height share from 11 nm to 7, and it deepens the shadows cast by the mask's raised pattern. For lines of 14.4 nm, focus allows 15 nanometres for each contributor and blur 1.1.

How much does the steeper angle cost? Two estimates. The mask's pattern is a raised absorber about 60 nanometres thick (assumed). Light that arrives and leaves at an angle is shadowed at each edge: by 3.2 nm at the wafer for 6 degrees, and 4.9 for 9.3. Mask makers correct for a known shadow, but here the correction is half as large again. Second, the mask's mirror coating reflects best at one angle. Across the cone of light the optics collect, the angle on the mask runs from 5.0 to 13.6 degrees in this design, against 1.3 to 10.7 in a production machine. That moves the coating's best wavelength by 2.5 percent across the cone instead of 1.8. With a coating band half a nanometre wide (assumed), the edge of the cone is reflected at 73 percent of the centre's strength instead of 86. Both effects are worse by about half, and neither forbids printing. We conjecture that the 13 nm rung stands on this design at a cost in contrast; a rigorous simulation of the mask has not been done.

The 8 nm rung has a public design after all, of an older kind. A Zeiss patent family from 2005 gives full tables for eight-mirror designs whose mirrors are all symmetric about one axis, so this dossier's tracer can follow them [US 8,004,755]. The one traced here has an aperture of 0.5 and reduces fourfold. Its last two mirrors face each other and each has a hole in the middle to let the light through, so the centre of the beam is lost. Traced from the patent's numbers as relayed by an automated reader, it reduces by 4.00000 and delivers its light square to the wafer, and its printed spacings add up to the length the patent states. The trace also finds, by asking which rays fall into the holes, that the inner 35 percent of the beam's radius is lost; the patent says 36. The aperture of 0.5 is an input to the trace, not a result. The sharpness is less clean. As printed the image is out of focus by a third of a micrometre, which is less than the last digit of the table. With every mirror allowed to move by that last digit, the error is 0.08 of a wave, 1.1 nm, over the best part of the field, where the patent states 0.044; at the inner edge of the patent's own field it is 0.2 to 0.26. The gap is within what the printed table can resolve. Rounding every number again at random within its last printed digit moves the error anywhere between 0.05 and 0.20 of a wave, and one coefficient of the last mirror alone shifts it by 0.03. So over most of the field the trace agrees with the patent as closely as a table printed to six figures allows. At the inner edge it does not, and the relayed table has not been compared with the printed patent. Until it is, we conjecture, and do not claim, that this is the patent's design. At an aperture of 0.5, lines of 8.1 nm print at a difficulty factor of 0.30.

The trace also shows why this is not the design that was built. Its largest mirror is cut from a shape 0.88 metres across. Each of the eight must hold its tilt to 0.19 billionths of a radian and its position to 0.12 nm for one share, a little tighter than the first rung, with only 54 nm of depth of focus. The field is 13 millimetres wide, half the normal width. And the light must leave the mask at 8.7 degrees, in a cone reaching 7.2 degrees to either side, so rays meet the mask at anything from 1.5 to 15.8 degrees: far beyond what a mask's coating reflects evenly. That is the problem section 04 described, and it is why the real High-NA optics reduce eightfold in one direction. Mirrors for that have no axis of symmetry, and this dossier's tracer cannot yet follow them. So the third rung stands like this: a fourfold design at 0.5 has been traced and its first-order properties reproduced, its sharpness not confirmed, and it is a stepping stone, not the destination. Claim `D6`.

> **OPEN-UNVERIFIED** — **A first risk register — the drafter's judgment, not the author's.** Ranked by how likely each is to stop a builder. One: making the six mirrors to tens of picometres, the largest cut from a shape 0.72 metres across; single mirrors of the needed quality are reported by two makers and a full set near it by a third, but the recipe is not public, confidence low to medium. Two: measuring them well enough to know; laser tests repeating to 0.02 nm are published by two makers and a synchrotron method accurate to 0.04 nm by a laboratory, confidence medium. Three: a 250-watt source that keeps all but parts per million of its tin off the collector; shown only by its maker, confidence low. Four: reliability over months; learned only by running, confidence low. Five: contamination and a defect-free mask; confidence medium to low. Six: the tables, in six axes with real flexing; near published practice, confidence medium. Seven: heat control; medium. Eight: sensors and their steady errors; medium. Nine: mirror coatings; demonstrated in open literature, confidence medium to high. The first experiment this ordering suggests is to polish and measure one mirror. Claim `H3`.

### The 17-nanometre machine as proposed

This section was built up in steps, so some of its earlier paragraphs give figures that later work replaced. This paragraph states the design as it stands. Where an earlier paragraph differs, this one and the blueprint file are current. Six mirrors at an aperture of 0.25 print through a strip of light 1 mm wide, lit by two poles matched to the pattern. The source is specified at 300 watts, of which the budget uses 250; that fifth in reserve is there because the light budget is the least certain part of the design, and sources of more than 500 watts are reported for current machines [Maas ’23]. With 1.3 watts at the wafer the table moves at 0.25 metres a second and the machine is expected to print 136 wafers an hour at 20 mJ/cm², or 148 if the whole reserve reaches the wafer. The image has a steepness of 2.46, and 2.11 after a 3 nm blur in the resist. The wavefront budget comes to 0.23 nm of an allowed 0.30, with mirrors polished to 0.04 nm. Focus errors come to 46 nm against a half-range of 65 to 125. Overlay comes to 0.77 nm against 1.18, if its twelve rows are independent. Dose repeats to 0.39 percent of an allowed 0.5, and line width holds to 0.15 nm of an allowed 0.34. Each of these is either a calculation inside a stated scope or an allowance this dossier chose. Together they are a candidate for a proposed blueprint, and the next paragraph but one reports how that candidate fared under review. Claim `G7`.

What makes a paper design worth an engineer's time is knowing what to test first. The blueprint file now carries 22 build tests. Each names the numbers it settles, what to build as a test article, what to measure, the pass mark, and what the design does if the test fails. A script refuses to write the list if any unverified number or allowance is left without a test. The first three put most of the design at risk soonest. Can an illuminator put 66 percent of its light into a strip 1 mm wide? If it manages only 55, the source's reserve absorbs the loss; below that, the machine slows in proportion, to 118 wafers an hour at 1 watt. Can a mirror be made, and proven, to 0.04 nm? At 0.05 the margin for sharpness falls from 23 percent to 9. Can the heat on a mirror be balanced to a tenth or better? If not, the allowance for heat grows and takes margin from two budgets. A result reported against a test's number maps straight back to the rows of the design it confirms or kills. Claim `E17`.

The candidate then faced a fifth hostile referee, a fresh session that had seen none of this work, and it failed. The referee rebuilt the mask and image calculations with code of its own and they agreed; the ray trace, the prescription and the arithmetic of every budget also reproduced. The budgets themselves did not survive. Five findings were major, and this dossier's own reruns confirm them. Focus: the 130 nm range was computed with only the design's own lens errors. With the mirror, alignment, drift and heat errors the wavefront budget allows, and the jitter the line-width budget allows, it shrinks to between 80 and 115 nm here, and to as little as 40 in the referee's trials, against the 92 the focus budget needs. Overlay: the target is a difference between two machines, but the rows are errors of one exposure on one machine. Counted as a difference, the same rows come to 1.08 nm and leave 8 percent, not 35. The tables: the simulation behind their rows ran at a different speed, acceleration and strip width from the design, and at the design's values a table needs 19 thousandths of a second to settle, not the 16 that was booked, unless its mass is known ten times better. Pattern shift: 1.7 nm per nanometre is an average over very unequal kinds of lens error, from 0.4 for one kind to 6.5 for another, and the correction the budget relies on has no named mechanism. Heat: the allowance meant for all six mirrors was given whole to each one, which would add up to 0.086 nm. Thirteen further findings are smaller, among them that the consistency check added in the last step would not have caught a changed total. So this remains a candidate, not a proposed blueprint. None of the five looks like a wall. Each is a calculation to redo honestly, and some of them are expected to cost speed or tighten a part's specification. Claim `E18`.

### What a blueprint still needs

Think of five levels. Level one, this section, says what each part must do. Level two says how: which loops, sensors and motors, and how fast each must act. That level can be tested without hardware, because a control loop can be simulated and its error computed; it is this dossier's next step. Level three is the parts themselves: mirror glass, clamps, motors, coatings. Patents and papers describe some of them. Level four is the models and calibrations, such as the wafer-heating model with its tens of thousands of variables. Those are fitted to measurements of real machines. Level five is the tools that make and test the parts, such as the instruments that measure a mirror to ten picometres, and the suppliers who run them.

What, then, would count as a proposed blueprint for the 17 nm machine? Six conditions, set on 9 December 2026. It is complete: every part has a design choice, numbers with tolerances, and a test with a pass mark that a builder can run. It closes on paper: the budgets for sharpness, focus, overlay, light and line width each add up with a fifth to spare, counting every allowance as a specification on a named part. It has one set of numbers, each with its label. Every unverified number names the hardware test that would confirm or kill it, so an engineer's result maps straight back to a row. A fresh hostile referee finds no contradiction in it. And it stays inside its limits: it is not ASML's design, it stops at specification and test, and whether a machine built to it would compete is the author's forecast. When that was written only the last condition was met. After the work described above, the drafter judged the first four met. A hostile referee then judged that none of the first five is, for the reasons given above.

*Levels one and two can be reasoned out. Three can be pieced together. Four and five have to be built.*

## 10 A MACHINE SOMEONE COULD BUILD: TRADING SPEED FOR SIMPLICITY

The aim changes here. The goal is not ASML's machine. It is ASML's result: lines 13 nanometres wide, placed to a nanometre, across a whole wafer. So ask of each hard problem in this chapter: does it come from the result, or from producing the result 220 times an hour?

### What speed costs

Wafers per hour are set by how wide a strip the machine prints in one pass and how fast the wafer moves. ASML's strip is 26 millimetres wide. Most of what is hard follows from that width and that speed. A wide, sharp field needs six large mirrors. Six mirrors and a wide field need hundreds of watts of light. The light heats the wafer and the mirrors, and that heat must be modelled away. The speed needs tables that pull 8 g. The size of the printed lines depends on none of this. It depends on the wavelength and the numerical aperture (section 02).

### A precedent with two mirrors

Research laboratories have printed at the leading edge for years with far simpler optics. The tool at Lawrence Berkeley National Laboratory that resist makers use has two mirrors, a numerical aperture of 0.5 and a resolution limit of 8 nanometres [Anderson ’19]. Its measured optical error is 0.21 nm at the centre of the field [Naulleau ’15], the same as the figure often quoted, without a source, for production machines. The price is the field: 0.2 by 0.03 millimetres. It prints test patches, not wafers, and its light comes from a synchrotron.

### The proposal: scan a small field

We conjecture that the simplest machine that reaches the result is a cross between the two: a two-mirror optic with a small field, and tables that sweep the mask and the wafer past it in narrow stripes until the wafer is covered. Take a field 0.2 millimetres wide and 0.5 long, at the NXE's numerical aperture of 0.33. Covering a wafer then means 412 metres of stripe. At a gentle 0.1 metres a second that takes 69 minutes, and the machine makes 0.85 wafers an hour. With a field 0.6 millimetres wide and ASML's scan speed it would make about 7. That is between 30 and 260 times slower than an NXE:3800E. It is a machine for making leading-edge chips at all, not for making them cheaply.

### What becomes easier

The light first. The wafer needs 6 thousandths of a watt, 500 times less. With only five reflections on the way, about 82 thousandths of a watt at the doorway would do, against 500 watts. At the efficiencies of section 03 and an assumed 2 percent conversion, that is a laser of about 22 watts: a thousandth of ASML's, and an ordinary industrial product. Two conditions come with it. A small field can only accept light from a small plasma, under about 90 micrometres across. And each point still needs its few hundred pulses, so the laser must fire about 50,000 times a second.

Heat nearly disappears. The first mirror absorbs 8 thousandths of a watt instead of 25 watts, so the heaters and matched glass of section 09 are not needed. In the wafer, the same energy arrives over an hour instead of seconds, and silicon carries it 1.3 millimetres sideways while the slit passes. The local warming is 0.018 of a degree, 13 times less, and the distortion about 0.12 nm: inside its share with no correction at all. The 56-fold cut of section 09 becomes none.

The tables need 0.3 g, not 8. The optics' magnification may be wrong by 2.8 parts in a million where the wide field allows 0.02, because an error at the edge of a narrow field is small. Two mirrors may each be wrong by 71 picometres where six may be wrong by 41, and they are small enough to test with published methods. And the mask's height (section 09) no longer has to be right; it only has to be known, because a narrow stripe can be shifted to compensate.

*(figure: What giving up speed buys — A small-field scanner (0.2 mm field, 0.1 m/s) against an NXE:3800E, as ratios computed in this section: table acceleration, tolerance on magnification, drive-laser power and EUV power at the doorway. The lower row is what is paid: throughput. The NXE figures are vendor specifications [REPORTED]; the small-field machine is this dossier’s untested design conjecture [OPEN-UNVERIFIED], and its numbers are estimates under stated assumptions [OPEN-CAVEATED].)*

### What does not

Four things stay hard, and one gets harder. The tables must still hold 0.28 nm, now for an hour instead of sixteen seconds, so slow drift replaces fast vibration as the enemy; the answer is to re-measure the wafer's marks at every chip. The stripes must join: 130 seams cross every chip, each needing the same 0.28 nm and a smooth blend of dose, something only electron-beam writers do routinely. The two mirrors must still be made to tens of picometres. Masks, resist and a clean vacuum are needed as before, and the photon wall of section 07 does not move. And nobody has shown that a two-mirror design gives a sharp field 0.2 millimetres wide at this numerical aperture with a scanning mask; that is an assumption, and the first thing to test.

> **OPEN-UNVERIFIED** — **Honest label:** the small-field scanner is this dossier's design conjecture. No such machine exists, and nobody has checked the design. It rests on one published precedent, a research tool that prints small patches, and on arithmetic. Other routes to the same result exist and are not analysed here: printing each layer several times with older light, writing directly with electron beams, and pressing patterns with a mould. Claim `C0` in the ledger, an open challenge: **the first person to show why this cannot work, or that it has been tried, gets named credit in the next version.**

> **OPEN-CAVEATED** — **Verified within a stated scope:** the ratios in this section are recomputed by the console from stated inputs: the field size, scan speed, number of reflections, conversion efficiency and heat spreading are this dossier's assumptions. Claims `C1` to `C4`. This section has not been through adversarial review.

*Most of what makes the machine impossible to copy is the price of speed. Give up the speed and what is left, we conjecture, is two small mirrors, a very good table and patience.*

## 11 WHAT COMES NEXT, AND WHO ELSE

The counting wall gives one way to read ASML's roadmap. A brighter lamp can be spent on speed or on dose; ASML presents it as speed. A more transparent pellicle (A pellicle is a membrane a few tens of nanometres thick stretched in front of the mask to keep dust off it. A speck on the mask would print on every chip; a speck on the pellicle is out of focus and harmless. The light passes through it twice, on the way in and on the way out, so a 90% transparent pellicle costs 19% of the light.), masks that give a sharper image and resists that absorb more all buy photons or contrast directly. A pellicle that passes 90 percent, crossed twice, keeps only 81 percent of the light [LaPedus ’21].

> **REPORTED** — **Non-independent source:** the headline item is a 1,000-watt source. ASML's 2025 annual report says a first 1,000 W source was demonstrated in April 2025 [ASML AR ’25]. Every technical detail — about 100,000 droplets a second, three laser pulses per droplet, products around 2030 — comes from press accounts of a single Reuters interview, which this dossier read only through those accounts [van Gerven Feb ’26] [Shilov Feb ’26]. None says whether the power was held under dose control or for how long. That matters: in 2019 ASML showed 500 W, but in bursts 15 thousandths of a second long with the source idle 97 percent of the time [Fomenkov ’19]. The mundane reading is that 1,000 W is a laboratory milestone of the same kind, years from a factory.

The High-NA machine is in a similar in-between state. By ASML's announcement, Intel began shipping a product with High-NA layers in July 2026, on layers that can also be made the older way [ASML Jul ’26]. TSMC, the largest customer, said in 2025 that it would not use High-NA for its next two generations [Shilov May ’25] and has since committed to 2030 [TSMC ’26]. Beyond it, Zeiss and ASML have published a study of a still wider “Hyper-NA” design, 0.75 or more [Patra ’26]. The arithmetic shows why nobody is hurrying: printing 5 nm at 0.75 would need k1 of 0.28, closer to the limit than EUV has ever run, with a depth of focus of only 24 nanometres.

> **REPORTED** — **Non-independent source:** and the challengers. Press summaries of a Reuters investigation describe a prototype in Shenzhen that generates EUV light but has made no working chips [TechRepublic ’25]. A Chinese company reports a light source of more than 15 W, stable to 5% [TrendForce ’26]; ASML ships 600 W, and published half-a-percent dose stability for its 250 W source. In the United States and Japan, public money is going into a different kind of lamp altogether, the free-electron laser, with first prototypes due between 2028 and 2030 [NIST ’26] [KEK ’25]. On paper, and before the losses of piping light to ten scanners, it would be four to ten times more efficient than the analyst's estimate for tin plasma. And an American startup, Substrate, claims an X-ray machine with overlay under 1.6 nm [Shilov Oct ’25]. All of this is company claims and press reports. The equally prominent mundane fact: none of these efforts has had an overlay, dose-stability or uptime figure for a complete machine confirmed by anyone but itself.

If the conjecture of section 06 is right, it suggests a yardstick for any challenger: not how many watts of EUV they can make, but whether they have the sensors, the models and the fleet of installed machines needed to turn watts into nanometres. ASML has been building those since 1984. If the conjecture is wrong, the yardstick is wrong with it.

### Five proposed forecasts, each with a date on which it can be marked wrong

The five estimates below were drafted by the AI system that wrote this chapter. They become the author's forecasts only when he signs them; until then read them as proposals. Each resolves on public statements by the named parties, including press reports that quote them; if no qualifying statement exists on the date, the forecast resolves as false.

> **FORECAST** — **F1 — proposed estimate, ~65%:** High-NA becomes a production tool. ASML's own forecast is 90% availability by the end of 2026, from 84% in July; the estimate allows a year of slippage and the chance that ASML stops disclosing the number, as it has for the older fleet. **Signpost:** by 2027-12-31, ASML states a fleet-average availability of at least 90% for its EXE systems. Drafted by AI; awaiting the author's sign-off.

> **FORECAST** — **F2 — proposed estimate, ~55%:** a second chipmaker ships on High-NA. Trade press reports two memory makers aiming at production use by 2028; such dates slip about as often as they hold. **Signpost:** by 2028-12-31, a chipmaker other than Intel, or ASML naming that chipmaker, announces volume shipments of a product with at least one High-NA-exposed layer. Drafted by AI; awaiting the author's sign-off.

> **FORECAST** — **F3 — proposed estimate, ~30%:** the kilowatt source reaches a customer. ASML went from a 500 W burst demonstration in 2019 to shipping 500 W about five to six years later; the same lag from April 2025 lands around 2030–31. Press accounts of ASML's roadmap put the machines that need it in the early 2030s, and the new source also needs new debris handling, pellicles and resists. **Signpost:** by 2031-12-31, ASML states that it has shipped to a customer a scanner whose source is rated at 1,000 W or more at intermediate focus. Drafted by AI; awaiting the author's sign-off.

> **FORECAST** — **F4 — proposed estimate, ~50%:** carbon-nanotube pellicles enter production. Suppliers are building capacity [Mitsui ’24], but no chipmaker has confirmed use. **Signpost:** by 2028-12-31, a chipmaker, ASML or a pellicle supplier names a customer using carbon-nanotube pellicles in volume production. Drafted by AI; awaiting the author's sign-off.

> **FORECAST** — **F5 — proposed estimate, ~80%:** ASML stays alone in EUV to 2030. **Signpost:** on 2030-12-31, no organisation other than ASML has a scanner working at 13.5 nm in volume chip production, and none has one whose overlay of 2 nm or better has been reported by a party other than its maker. Machines at other wavelengths do not count; a maker's own claim does not count. Resolves by a documented search on that date. Drafted by AI; awaiting the author's sign-off.

## 12 A SANDBOX, AND A READING LIST

This section holds two things kept apart from the main argument: one deliberately speculative idea, and the list of what would settle the open claims.

> **EXPLORATORY** — **Exploratory conjecture — asserts no truth value, and nothing above depends on it.** **Premise:** if the keynote's two endpoints are right — accuracy up a thousandfold while correctable parameters grew ten-thousandfold — and if that relation is a law rather than a coincidence, then accuracy improves as the three-quarter power of correction capacity. **Predicted signature:** each further halving of overlay needs about two and a half times as many independent corrections, so a machine holding 0.45 nm between machines should expose roughly 2.5 times as many adjustable parameters per exposure as today's NXE:3800E. **Cost:** the law is drawn through two points read from damaged text; it names no mechanism; today's parameter count is itself unpublished, so the prediction cannot yet be tested; and section 07 suggests the law must end where the error stops being correctable at all. Ledger claim `X1`.

What would move the open claims to established? Mostly, reading. Seven documents hold most of what this chapter could not verify: the two journal papers describing the High-NA system (2017 and 2024); the 2024 conference paper on the 500 W source; the Zeiss optics papers of 2017 and 2024; the 2011 control-engineering review by Butler; and the 2026 Hyper-NA paper [Patra ’26]. An eighth, the control engineers' tutorial of 2020, was supplied by the author after the first draft and has been read; the audit trail records what it changed. All sit behind a publisher's wall that turned away the automated readers used here. A person with library access could close most of the amber boxes on this page in an afternoon, and anyone who does will be named in the next version.

Three things would need more than reading. The conjecture of section 06 would be supported by a published error budget showing, loop by loop, an uncorrected error many times the specification; it would be refuted by one showing those ratios near one. The photon wall would be tested by a production process shown to run well below k1 of 0.3 in a single exposure. And the reported specifications would become established the day someone other than ASML publishes a measurement of a current machine.

## 13 SYNTHESIS

How does ASML reach its numbers? The plain parts of the answer are established. A tin plasma, because tin happens to shine at the right colour. A long-wavelength laser, because it makes a plasma thin enough to see out of. Mirrors of molybdenum and silicon, because nothing else reflects, and even they lose three photons in ten. Lopsided optics in the newest machine, because a mirror mask leaves no other way to widen the cone. And at the end, a few photons per square nanometre, because that is what one percent of a 99-percent-inefficient lamp amounts to.

The numbers on the specification sheet are reported, not established. They are ASML's, they carry footnotes, and the gap between a rated 175 wafers an hour and an accepted 135 is a fair measure of how to read them.

Where the sources ran out, arithmetic was asked instead. The unverified figures for the optics, the dose, the stages and the sensors all turn out to be the size physics allows; the light that reaches the wafer comes out lower than a count of mirrors predicts; and the lamp's power and the High-NA mirror count each leave a question.

From the specifications alone, a first requirements tree can be drawn: what each table, mirror, frame and mask must hold for the numbers to come out. It is this dossier's design, not ASML's, and it is only the first of five levels a blueprint would need. And if the aim is the result and not the machine, most of the difficulty turns out to be the price of speed: a small-field scanner a hundred times slower would need a thousandth of the laser and almost none of the heat corrections. That design is a conjecture nobody has tested.

The explanation that would tie it together is open. From every angle this chapter could reach, the machine looks like stable hardware wrapped in loops that measure and correct. That picture, if it survives the reading list, would account for the precision. It would not account for the speed, which is bought with raw power, or for the reliability, which is chemistry, or for the things that must simply be made right. And it ends at a wall no loop can climb, where the remaining error is the random arrival of light. On this reading, the frontier of the most precise machine ever sold is no longer in the machine.

*Much of what repeats appears to have been corrected. What is left is, more and more, counting.*

## References

- **Shilov Mar ’24** — Shilov (Tom’s Hardware, 2024). Reports ASML's first delivery of the NXE:3800E in March 2024. Used here only for that date. *‘ASML delivers 3rd generation EUV chipmaking tool for 2nm and beyond’, Tom’s Hardware, 16 Mar 2024, https://www.tomshardware.com/tech-industry/manufacturing/asml-delivers-3rd-generation-euv-chipmaking-tool-for-2nm-and-beyond*

- **van Gerven Dec ’25** — van Gerven (Bits&Chips, 2025). Dutch trade press reporting that Intel had begun acceptance testing of the EXE:5200B, including the 0.7 nm overlay figure. A press relay of vendor and customer statements. *‘Intel begins acceptance testing of ASML’s EXE:5200B high-NA EUV scanner’, Bits&Chips, 16 Dec 2025, https://bits-chips.com/article/intel-begins-acceptance-testing-of-asmls-exe5200b-high-na-euv-scanner/*

- **Maas ’23** — Maas, with Lercel, Smeets & Young (ASML, 2023). The NXE:3800E acceptance targets: overlay at most 0.8 nm same-chuck and 0.9 nm machine-to-machine, a stated capability of 1.4 nm on product, and at least 220 wafers an hour for 96 full fields at 30 mJ/cm², with more than 500 W of source power. The primary document for today's low-NA headline numbers — and the vendor's own. *‘EUV Industrialization’, 2023 EUVL Workshop, paper P62, https://euvlitho.com/2023/P62.pdf*

- **ASML AR ’25** — ASML Holding N.V. (annual report, 2026). States 220 wafers an hour for the NXE:3800E (230 in the CEO interview in the same report), 175 for the EXE:5200B, and that a first 1,000 W source was demonstrated in April 2025. The company's own account of its products. *ASML 2025 Annual Report, Strategic report section, https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf*

- **van Gerven Feb ’26** — van Gerven (Bits&Chips, 2026). Reports ASML's 1,000 W source proof of concept and describes the current baseline as 60 kHz and 600 W. One of four press relays of a single Reuters interview; none says whether the power was dose-controlled or sustained. *‘ASML hits 1,000 W in EUV source proof of concept’, Bits&Chips, 24 Feb 2026, https://bits-chips.com/article/asml-hits-1000-w-in-euv-source-proof-of-concept/*

- **TechNews ’26** — TechNews Taiwan (2026). Reports an ASML product manager at SEMICON Taiwan giving 135 wafers an hour as the EXE:5200B customer-acceptance figure, 84% fleet availability, and more than 1.35 million wafers exposed on High-NA. A press relay of ASML statements. *TechNews, 1 Sep 2026, https://technews.tw/2026/09/01/high-na-euv-moving-towards-the-era-of-high-volume-production/*

- **Shilov Sep ’26** — Shilov (Tom’s Hardware, 2026). Reports Intel's statement that it has processed more than a million wafers on High-NA machines, and gives 125 wafers an hour for the EXE:5200B when half-size fields must be stitched. A press relay of company statements. *Tom’s Hardware, 8 Sep 2026, https://www.tomshardware.com/tech-industry/semiconductors/intel-surpasses-one-million-high-na-euv-wafers-processed-outpaces-the-rest-of-the-industry-combined-company-also-trailblazing-giant-6-12-photomasks-to-speed-production-and-lower-costs1*

- **Peters ’22** — Peters (Semiconductor Engineering, 2022). Trade-press reporting, quoting ASML and Fractilia, that leading fabs ran 2–2.5 nm on-product overlay in 2022 and that random effects make up about half of the edge-placement budget at the 3 nm node. *‘How Overlay Keeps Pace With EUV Patterning’, Semiconductor Engineering, 9 Aug 2022, https://semiengineering.com/how-overlay-keeps-pace-with-euv-patterning*

- **Jones ’22** — Jones (SemiWiki / TechInsights, 2022). Relays ASML's 2022 conference figures for fleet availability: a little under 90% for installed 0.33 NA tools and about 93% for the NXE:3600D, against about 95% for older deep-UV tools. The most recent low-NA availability numbers found. *‘ASML EUV Update at SPIE’, SemiWiki, 24 June 2022, https://semiwiki.com/semiconductor-services/techinsights/314387-asml-euv-update-at-spie/*

- **van Gerven Sep ’26** — van Gerven (Bits&Chips, 2026). Reports ASML's expectation that High-NA availability, 84% in July 2026, reaches 90% by the end of 2026, with ten systems running at four customers. A press relay of ASML's own forecast. *‘ASML expects high-NA EUV to reach production-grade availability by year end’, Bits&Chips, 2 Sep 2026, https://bits-chips.com/article/asml-expects-high-na-euv-to-reach-production-grade-availability-by-year-end/*

- **Fomenkov ’17** — Fomenkov, Brandt, Ershov, Schafgans et al. (Cymer/ASML, 2017). The source builders' own review of how the tin-plasma light source works and scales: droplet generation, pre-pulse shaping, conversion efficiency rising from about 1% to about 6%, a dose margin shrinking from 45% to 10%, and dose stability within ±0.5%. The fullest public description of the light source; peer-reviewed, written by an interested party. *Advanced Optical Technologies 6(3-4), 173–186 (2017), doi:10.1515/aot-2017-0029*

- **Fomenkov ’19** — Fomenkov (ASML Fellow, 2019). Slides giving the one fully specified operating point of a shipped source: 21.5 kW of CO2 light on the droplet at 50 kHz, 6.0% conversion efficiency, 41% collector reflectivity, 10% dose margin, 250 W out. Also collector wear per gigapulse and field dose statistics. *‘EUV Source for Lithography in HVM: performance and prospects’, 2019 Source Workshop, Amsterdam, 5 Nov 2019, https://www.euvlitho.com/2019/S1.pdf*

- **TRUMPF** — TRUMPF (product page, read Dec 2026). The laser maker's description of the drive laser: seed lasers of a few watts amplified in stages by more than 10,000 times to as much as 40 kW average power. Vendor description, used here only for the architecture of the amplifier chain. *TRUMPF, ‘EUV drive laser’, https://www.trumpf.com/en_US/products/lasers/euv-drive-laser*

- **Versolato ’19** — Versolato (ARCNL, 2019). An independent topical review of the atomic and plasma physics behind tin EUV sources: which ions emit, why the plasma must be near 20–40 eV, why a long drive wavelength helps, and a realistic efficiency ceiling near 9%. It is the physics bedrock this chapter's source section stands on. *Plasma Sources Sci. Technol. 28, 083001 (2019), doi:10.1088/1361-6595/ab3302*

- **Torretti ’20** — Torretti, Sheil, Schupp et al. (ARCNL / Los Alamos, 2020). Showed that most of tin's 13.5 nm emission comes from transitions between multiply-excited states, not the textbook singly-excited ones. It matters here as independent confirmation that the atomic physics of the source is understood from first principles. *Nature Communications 11, 2334 (2020), doi:10.1038/s41467-020-15678-y*

- **Hemminga ’22** — Hemminga, Versolato & Sheil (ARCNL, 2022). Radiation-hydrodynamic simulations comparing drive-laser wavelengths from 1 to 10.6 µm: the CO2-driven plasma has an EUV optical depth near 0.5 against about 6 for a 1 µm laser. This is the quantitative reason the long-wavelength laser lets the light escape. *arXiv:2208.14223 (2022)*

- **Shilov Oct ’24** — Shilov (Tom’s Hardware, relaying TechInsights, 2024). Relays an analyst estimate that a low-NA EUV scanner draws about 1,170 kW and a High-NA tool about 1,400 kW. ASML publishes no per-tool power figure, so every efficiency number built on this is an estimate. *Tom’s Hardware, 31 Oct 2024, https://www.tomshardware.com/tech-industry/each-euv-chipmaking-tool-consumes-as-much-power-as-a-small-city-euv-fabs-to-consume-54-000-gigawatts-by-2030-more-than-singapore*

- **Feigl ’09** — Feigl et al. (Fraunhofer IOF with Cymer, 2009). Reports the first large collector mirror: more than 660 mm across, gathering 5.5 steradians, with measured reflectivity of 57–65% across its surface. It is the only primary description of the collector's size this dossier found. *Fraunhofer IOF Annual Report 2009, https://www.iof.fraunhofer.de/content/dam/iof/en/documents/publications/annual-report/2009/Beitrag_T_Feigl.pdf*

- **Lin ’23** — Lin, Chen, Wei, Yang & Leng (2023). A review of how unwanted wavelengths are removed from a tin-plasma source, including a grating etched into the collector that cancels reflected infrared light, and membrane transmissions of 85% and 90.6%. Independent of ASML. *High Power Laser Science and Engineering 11, e64 (2023), doi:10.1017/hpl.2023.53*

- **Piskin ’25** — Piskin, Volynets, Lee, Nam & Kushner (Michigan / Samsung, 2025). An independent model of the hydrogen plasma inside an EUV source. It describes commercial sources as running at 50–60 kHz and up to about 600 W, and notes that one nanometre of tin on a mirror can cut reflectivity by up to 10%. *Plasma Sources Sci. Technol. 34, 125007 (2025), doi:10.1088/1361-6595/ae2208*

- **van de Kerkhof ’21** — van de Kerkhof, Yakunin, Astakhov, van Kampen, van der Horst & Banine (ASML, 2021). Describes the roughly 5 Pa hydrogen atmosphere inside the scanner and the plasma the EUV light creates in it, and gives the light's time structure: pulses shorter than 100 nanoseconds, about 5 mJ each, in trains of about 5,000. Peer-reviewed, by ASML authors. *J. Micro/Nanopattern. Mater. Metrol. 20(3), 033801 (2021); arXiv:2105.10029*

- **Bajt ’01** — Bajt, Alameda, Barbee et al. (Lawrence Livermore, 2001). Measured 68.2–68.8% reflectance for standard molybdenum/silicon multilayers with a 6.9 nm period, and 70.0% at 13.5 nm when ultra-thin boron-carbide barriers were added. This national-laboratory result is why every mirror in the machine loses about 30% of the light. *‘Improved reflectance and stability of Mo/Si multilayers’, LLNL report UCRL-JC-145925, 22 Oct 2001 (conference version of Opt. Eng. 41, 1797 (2002)), https://digital.library.unt.edu/ark:/67531/metadc733828/*

- **Yulin ’16** — Yulin, Naujok, Müller & Kaiser (Fraunhofer IOF, 2016). A second laboratory's multilayer result: 69.9% reflectance with a 0.50 nm bandwidth. Two independent institutes landing within a fraction of a percent of each other is what makes ‘about 70%’ an established ceiling rather than a vendor claim. *Poster, PXRNMS Workshop, University of Twente (2016), https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/poster-presentations/yulin-pxrnms-2016-development-of-xuv-multilayer-coatings-in-iof.pdf*

- **van Kampen ’16** — van Kampen (ASML Research, 2016). Counts about ten mirrors in a scanner and states the contamination budget: a 1% loss per mirror costs about 10% of productivity, and 1% is roughly five atomic layers of carbon. It explains why the whole optical path runs in a thin hydrogen atmosphere. *‘EUV optics lifetime’, PXRNMS Workshop, University of Twente, 10 Nov 2016, https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf*

- **Zeiss ’19** — Migura (Carl Zeiss SMT, 2019). Zeiss's stated coating requirements for scanner mirrors: reflectivity above 67%, with layer thickness and lateral uniformity each controlled to better than 0.2%. Vendor figures. *‘Optics for EUV Lithography’, EUVL Workshop, Berkeley, 12 June 2019, https://www.euvlitho.com/2019/P24.pdf*

- **Zeiss ’18** — Migura (Carl Zeiss SMT, 2018). Zeiss slides stating that a mirror surface is polished to about 50 pm rms, that the interferometers measuring it repeat to about 10 pm and reproduce to about 20 pm, and that manufacturing and metrology close the loop on the mirror's shape. The maker's own description of how its mirrors are made. *‘Optics for EUV Lithography’, EUVL Workshop, Berkeley, 13 June 2018, https://www.euvlitho.com/2018/P22.pdf*

- **Zeiss ’21** — Wischmeier, Graeupner, Kuerz (Zeiss), Stoeldraijer & van Schoot (ASML) (2021). High-NA optics status: a figure target near 20 pm rms, measured roughness of 42–61 pm, and a 26 × 1.6 mm exposure slit at the wafer. Vendor slides. *‘High NA EUV optics: a big step in lithographic resolution’, EUVL Workshop, 10 June 2021, https://euvlitho.com/2021/P52.pdf*

- **La Fontaine ’25** — La Fontaine et al. (Lawrence Berkeley National Laboratory, 2025). Status of a research exposure tool built around Zeiss 0.5 NA EUV optics, with a measured wavefront error of 0.31 nm rms and stray light below 2%. It is the nearest thing to an outside measurement of Zeiss EUV optics, on a research instrument rather than a production scanner; read through the research notes, not re-read. *Proc. SPIE 13686 (2025), doi:10.1117/12.3074981*

- **Heil ’15** — Heil, Kneer, Migura et al. (Zeiss) with van Schoot (ASML) (2015). The design study that chose anamorphic optics for High-NA: above about NA 0.4 the light cones at the mask overlap unless the mask is demagnified more, so the scan direction went to 8× and the field halved to 26 × 16.5 mm. *‘Anamorphic High NA Optics enabling EUV Lithography with sub 8nm Resolution’, International Symposium on EUVL, Maastricht, 7 Oct 2015, https://euvlsymposium.lbl.gov/pdf/2015/Oral_Wednesday/Session9_EUV%20Lithography%20Extendibility/S9.2_Heil.pdf*

- **Hsu ’17** — Hsu & Liu (Brion/ASML, 2017). A journal account of the consequences of anamorphic High-NA imaging for mask making and for depth of focus. Used here as the peer-reviewed companion to the Zeiss design slides. *Advanced Optical Technologies 6(3-4), 293–310 (2017), doi:10.1515/aot-2017-0024*

- **Zeiss ’24** — Kaumanns, Neumann, Conradi & Graeupner (Zeiss, 2024). Status of the High-NA optics as shipped: anamorphic 4×/8× reduction with a 5.355° chief-ray angle, and mirror positioning controlled below 0.1 nanoradian. Vendor slides. *‘Status and outlook of EUV optics at ZEISS’, EUVL Workshop, 6 June 2024, https://euvlitho.com/2024/P22.pdf*

- **TSMC ’26** — TSMC and ASML (joint press release, 2026). Announces a plan to move from 6-inch to 12-inch masks (pilot line 2031, production 2033) and commits TSMC to High-NA production from 2030. The larger mask would undo the half-size field that anamorphic optics forced. *TSMC press release, 8 Sep 2026, https://pr.tsmc.com/english/news/3338*

- **Erdmann ’17** — Erdmann, Xu, Evanschitzky, Philipsen, Luong & Hendrickx (Fraunhofer IISB / imec, 2017). Simulations of how a thick absorber lit at 6° distorts the image: orientation-dependent shadowing and focus shifts of tens of nanometres. Because these errors are predictable, they can be pre-corrected in the mask design. *Advanced Optical Technologies 6(3-4), 187–201 (2017), doi:10.1515/aot-2017-0019*

- **Lowisch ’12** — Lowisch, Kürz, Conradi, Kaiser, Seitz & Wittich (Zeiss, 2012). The design and measured quality of the six-mirror 0.33 NA optics: 4× reduction, 6° chief-ray angle, wavefront error below 0.4 nm rms, flare about 4%. These remain the most recent system wavefront and flare numbers in the open record. *‘Optics for the NXE:3300’, International Symposium on EUVL, 3 Oct 2012, https://euvlsymposium.lbl.gov/pdf/2012/pres/M.%20Lowisch.pdf*

- **ASML ’24** — ASML (news story, 2024). ASML's statement that the High-NA wafer stage accelerates at 8 g and the reticle stage at 32 g — twice and four times the previous platform — and that the exposure field is half the size. Vendor statement. *‘5 things you should know about High NA EUV lithography’, 25 Jan 2024, https://www.asml.com/en/news/stories/2024/5-things-high-na-euv*

- **van Schoot ’22** — van Schoot (ASML, 2022). ASML's 2022 High-NA roadmap, including the throughput model that counts 188 half-fields per wafer. Used here for that field count and for showing how early throughput targets drifted. *‘High NA EUV: Getting closer to introduction’, EUVL Workshop, 7 June 2022, https://euvlitho.com/2022/P3.pdf*

- **ASML mechatronics** — ASML (technology page, read Dec 2026). ASML's statement that wafer position is measured about 20,000 times a second by sensors accurate to about 60 picometres. Generic to its scanners, not specific to a model; vendor statement. *‘Mechanics & mechatronics’, https://www.asml.com/en/technology/lithography-principles/mechanics-and-mechatronics*

- **Heertjes ’20** — Heertjes, Butler, Dirkx, van der Meulen, Ahlawat, O’Brien, Simonelli, Teng & Zhao (ASML / Cymer, 2020). A tutorial by ASML’s and Cymer’s own control engineers on how wafer scanners are controlled. It shows the two-stage tables, feedforward for the planned motion and feedback for disturbances, a worked example with a 300 Hz loop sampled at 5 kHz, and wafer-heating corrections: cooling plates that cut distortion about tenfold and a model-based correction said to cut overlay error about sixfold more. It gives architecture and examples, not the specifications of a named EUV machine. Peer-reviewed conference tutorial by vendor authors; read in full from a copy supplied by the author. *‘Control of Wafer Scanners: Methods and Developments’, Proc. 2020 American Control Conference, 3686–3703, doi:10.23919/ACC45564.2020.9147464*

- **Mathijssen ’21** — ASML (news story on Fellow Simon Mathijssen, 2021). Explains that a wafer arrives on the stage placed only to about 80 micrometres, and that the alignment sensor then finds it to a fraction of a nanometre using tens of marks read in several colours. *‘Aligning lithography to the nanometer’, 22 Dec 2021, https://www.asml.com/en/news/stories/2021/fellow-simon-mathijssen-aligning-lithography-nanometer*

- **Donose ’20** — Donose (ASML, 2020). An engineering case study of a contactless hydrogen valve on the wafer stage that switches in 5 ms; one use is to condition the wafer thermally. It shows how heat is managed in a machine with no air. *‘Fast contactless hydrogen valve for wafer stage application’, DSPE DPPM case (2020), https://dspe.nl/knowledge/dppm-cases/fast-hydrogen-valve-for-wafer-stage-application*

- **Mastenbroek ’21** — Mastenbroek & van Schoot (ASML, 2021). Gives the NXE:3600D overlay at three nested levels — 0.9 nm same-chuck, 1.1 nm machine-to-machine, 1.7 nm on product — at 160 wafers an hour. Vendor slides. *‘High-NA EUV Progress and Outlook’, EUVL Workshop, 8 June 2021, https://www.euvlitho.com/2021/P3.pdf*

- **van Schoot ’17** — van Schoot, Troost, Pirati et al. (ASML) with Kneer, Kaiser et al. (Zeiss) (2017). The first full description of the High-NA machine concept, including the only published stage-accuracy test: 0.37 nm moving-average error on a mask-stage prototype against a 1.1 nm requirement. *‘High-NA EUV lithography enabling Moore’s law in the next decade’, EUVL Workshop, Berkeley, 15 June 2017, https://www.euvlitho.com/2017/P22.pdf*

- **US 8,809,823** — Senekerimyan & Wehrens (ASML patent, 2014). Describes how each droplet's crossing of a thin laser curtain triggers the firing of the main laser, while cameras steer later droplets. A patent shows design intent for an earlier generation, not what ships today. *US Patent 8,809,823 B1, granted 19 Aug 2014, https://patents.google.com/patent/US8809823*

- **ASML measuring** — ASML (technology page, read Dec 2026). ASML's statement that each scanner carries hundreds of sensors and thousands of actuators and can produce up to 31 terabytes of sensor data a week. Vendor statement; it indicates the scale of the measuring effort behind each machine. *‘Measuring accuracy’, https://www.asml.com/en/technology/lithography-principles/measuring-accuracy*

- **van den Brink ’16** — van den Brink (ASML, 2016). A keynote by ASML's long-time technology chief tracing overlay correction from 4 adjustable parameters in 1979 to 99 by 1993 and beyond: accuracy improved about a thousandfold while correction capability grew about ten-thousandfold. Read through imperfect text extraction, so its numbers are approximate here. *Proc. SPIE 9778, 977802 (2016), doi:10.1117/12.2225538*

- **Muller ’03** — Muller (2003, reissued 2023). A practitioner's account of how a wafer stepper's overlay budget was decomposed around 1999: about 60 nm machine-to-machine, split into dozens of contributions added linearly or in quadrature. It documents the budgeting method; it says nothing about today's machines. *‘The Waferstepper Challenge: Innovation and Reliability despite Complexity’, Gaudí systems architecting, https://www.gaudisite.nl/IRCwaferstepperPaper.pdf*

- **Fallica ’17** — Fallica, Haitjema, Wu, Castellanos Ortega, Brouwer & Ekinci (PSI / ARCNL, 2017). Measured how strongly photoresists absorb EUV: about 4.7–4.9 per micrometre for organic resists and 11–14.7 per micrometre for tin-based ones. These measurements fix how few photons a thin resist film can catch. *Proc. SPIE 10143, 101430A (2017), doi:10.1117/12.2257240*

- **Mack ’24** — Mack (Fractilia) with Singh & Gstrein (Intel) (2024). Measured lines made by EUV exposure followed by pitch-halving. At 21 nm final pitch the EUV-defined gaps varied locally by 2.09 nm and the local edge position by 1.58 nm, against 0.33 nm of wafer-level variation (all three-sigma, 8 nm segments, 64 images). It shows how large the random, place-to-place part of the error is; Fractilia sells the measurement software and Intel is an ASML customer. *‘Modeling Edge Placement Error Performance of EUV and DSA Multipatterning Processes’, SPIE Advanced Lithography + Patterning, 27 Feb 2024, https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/65df69745996692ba78de043/1709140343132/SPIE+2024+Mack+Intel+Stochastics+and+EPE.pdf*

- **Leray ’19** — Leray & De Bisschop (imec, 2019). Describes random printing failures — bridged or broken lines, missing contacts — whose probability climbs steeply on both sides of a narrow safe window. More light pushes back one cliff but not the other. *‘EUV lithography: sailing along the stochastic cliffs’, imec magazine, 28 June 2019, https://imec-int.com/en/imec-magazine/imec-magazine-july-2019/euv-lithography-sailing-along-the-stochastic-cliffs*

- **imec ’25** — imec (press release, 2025). Reports metal lines at 20 nm pitch, printed in a single High-NA exposure, with more than 90% electrical yield. This is the tightest pitch with published working-circuit evidence, well above the machine's 16 nm resolution limit. *‘Imec demonstrates electrical yield for 20nm pitch metal lines obtained with High NA EUV single patterning’, 24 Feb 2025, https://www.imec-int.com/en/press/imec-demonstrates-electrical-yield-20nm-pitch-metal-lines-obtained-high-na-euv-single*

- **ASML NXE:3400C** — ASML (product page, read Dec 2026). ASML’s specification page for the TWINSCAN NXE:3400C, the 0.33 NA scanner that began shipping in 2019: throughput of at least 170 wafers per hour at a dose of 20 mJ/cm² and at least 135 at 30 mJ/cm², with a 26 × 33 mm field. The pair of throughputs at two doses is what lets the exposure time be separated from the idle time. Vendor specification. *ASML, ‘TWINSCAN NXE:3400C’, https://www.asml.com/en/products/euv-lithography-systems/twinscan-nxe3400c*

- **US 7,394,083** — Cymer (patent on EUV source metrology, granted 2008). A patent by the maker of ASML’s EUV sources. In describing how to measure source power it states that a single reflection from a molybdenum-silicon mirror has a bandwidth of about 5%, 0.6 to 0.7 nm, and that ten reflections leave a band of about 2%, 0.27 nm, which is the band a lithography tool passes to the wafer. It fixes what ‘in-band’ power means. A vendor’s patent, read as excerpts. *US Patent 7,394,083, ‘Systems and methods for EUV light source metrology’, https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7394083*

- **Lowisch ’07** — Lowisch, Kuerz, Boehm, Mann, Muellender, Bollinger, Dahl, Muehlbeyer, Rennon, Rohmund, Dinger, Stein & Kaiser (Carl Zeiss SMT, 2007). Zeiss’s own conference slides on making EUV mirrors. They name the three methods (computer-controlled polishing, ion-beam figuring, magneto-rheological figuring), show one mirror at 0.04 nm of shape error, 0.13 nm of mid-scale ripple and 0.07 nm of fine roughness, a surface test repeatable to 0.012 nm and reproducible to 0.02 nm, and about 8% stray light for a six-mirror optic at an aperture of 0.25. A maker’s best-case slide; mirror sizes are not given in what was read. *‘Optics for EUV Lithography’, 2007 International EUVL Symposium, Sapporo, https://euvlsymposium.lbl.gov/pdf/2007/OP-01-Lowish.pdf*

- **Cummings ’13** — Cummings, Ashworth, Fan, Goldstein, Zhou, Wurm (SEMATECH); Bremer, Chin, Girard, Glatzel, Kennon, Kestner, Marchetti, Bajuk (Zygo); Gullikson, Miyakawa, Naulleau (LBNL); Soufli (LLNL); Kandel (2013). Slides on the first two-mirror EUV optic with an aperture of 0.5, built by Zygo for a research exposure tool. The first mirror met its targets: 0.10 nm of shape error, 0.089 nm of mid-scale ripple giving 0.7% stray light, 0.118 nm of fine roughness, with a shape test reproducible to 0.016 nm. It shows a second company, outside Zeiss, reaching EUV mirror quality. The maker’s own report, with national-laboratory co-authors. *‘The First 0.5 NA Projection Optic for EUVL Microfield Exposure Tool (MET5)’, 2013 International EUVL Symposium, Toyama, https://euvlsymposium.lbl.gov/pdf/2013/pres/S1-4_KCummings.pdf*

- **US 10,031,423** — Baer, Loering, Natt, Wittich, Laufer, Kürz et al. (Carl Zeiss SMT / ASML patent, 2018). A patent on keeping EUV mirrors in shape as they warm. Its simulation, for 16 W of light after the mask, has individual mirrors warming by about half a degree to a few degrees over hours; its remedy is glass chosen so that its thermal expansion is zero at each mirror’s working temperature, with a heater to hold the mirror there. A patent shows design intent, not what ships; only the first part of the text was read. *US Patent 10,031,423 B2, ‘EUV exposure apparatus with reflective elements having reduced influence of temperature variation’, granted 24 Jul 2018, https://patents.google.com/patent/US10031423B2*

- **US 6,033,079** — Hudyma (University of California / Lawrence Livermore National Laboratory; patent filed 1999). A patent giving the complete optical prescription of a six-mirror EUV projection system: numerical aperture 0.25, four-fold reduction, a ring-shaped field 26 mm long and 2 mm wide, 1.5 m from mask to wafer, with every radius, spacing and aspheric coefficient tabulated. It is used here as a public stand-in for production optics: this dossier traced rays through it with its own code and reproduced its stated properties. Transcribed by an automated reader; its legal status was not checked. *US Patent 6,033,079, ‘High numerical aperture ring field projection system for extreme ultraviolet lithography’, https://patents.google.com/patent/US6033079*

- **Zeiss ’22** — Bihr (Carl Zeiss SMT, 2022). Zeiss workshop slides on its EUV optics. They state that mirror tilts are controlled with sub-nanoradian accuracy for sub-nanometre image placement, and illustrate it with a laser deflected by the mirror hitting a golf ball on the Moon, about 390,000 km away. A vendor's statement and analogy, not a measurement. *‘EUV optics at ZEISS’ (presentation P53), 2022 EUVL Workshop, 9 Jun 2022, https://euvlitho.com/2022/P53.pdf*

- **US 7,375,798** — Hudyma, Mann & Dinger (Carl Zeiss SMT patent, granted 2008; priority 1999). A Zeiss patent on six-mirror EUV projection systems with embodiments from numerical aperture 0.20 up to 0.30, each with a tabulated prescription. It shows that designs above 0.25 are in the public record. The table for the 0.30 design is scrambled in the machine-readable text; this dossier rebuilt it and confirmed the reconstruction by ray trace, correcting two corrupt entries. Not checked by eye against the printed patent. *US Patent 7,375,798 B2, ‘Projection system for EUV lithography’, filed 24 Jan 2007, https://patents.google.com/patent/US7375798*

- **Cymer ’11** — Cymer (poster by D. Brandt, for I. Fomenkov and colleagues, 2011). A poster from the maker of ASML’s EUV sources on its first production source. It reports a collector mirror that gathers light over 5 steradians with an area-weighted average reflectivity of 52.1% at 13.5 nm, and collector lifetimes beyond 16 billion pulses. It gives the size of the first loss in the light path, before the point where source power is quoted. A maker’s own poster, read as extracted slide text. *2011 International Symposium on Extreme Ultraviolet Lithography, Miami, https://euvlsymposium.lbl.gov/pdf/2011/poster/David%20Brandt%20(Igor%20Fomenkov).pdf*

- **US 9,915,875** — Patent US 9,915,875 (inventors, assignee and year not read). A patent on EUV illumination optics. It describes the arrangement used in outline here: a first faceted mirror whose many small mirrors tilt individually, and a second faceted mirror in a pupil plane, so that where a facet sits decides the direction from which its light reaches the mask, and groups of first facets can be steered to chosen second facets. That is what lets light be gathered into poles by steering. Read only as a search excerpt; its identity is incomplete. *US Patent 9,915,875, ‘Illumination optical assembly for projection lithography’, https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9915875*

- **ASML ’19 (JPST)** — ASML authors (names not read), Journal of Photopolymer Science and Technology, 2019. A review of EUV lithography in production by its maker. It reports a 250 W source giving more than 140 wafers an hour at 20 mJ/cm², matched-machine overlay of 1.1 nm, and an illuminator on the NXE:3400 that concentrates light into as little as 20% of the pupil without energy loss. The last is the public evidence that poles can be formed by steering light, not blocking it. A vendor’s own paper, read as a search excerpt. *‘EUV Lithography Technology for High-volume Production’, J. Photopolym. Sci. Technol. 32(2), 195 (2019), https://www.jstage.jst.go.jp/article/photopolymer/32/2/32_195/_pdf*

- **Shintake ’24** — Shintake (Okinawa Institute of Science and Technology), 2024; author recalled by the drafter, not shown in the excerpt read. A preprint asking whether EUV lithography could use far less power. In setting out the problem it states that current exposure tools have six mirrors in the projection optics and four in the illuminator, each absorbing more than 30% of the light. That mirror count, from outside the makers, is what this dossier uses to narrow its estimate of where the light goes. Read as a search excerpt only. *‘Can we improve the energy efficiency of EUV lithography?’, arXiv:2405.11717, https://arxiv.org/abs/2405.11717*

- **Thakare ’23** — Thakare, Wu, Opsomer, Saadeh, Soltwisch, Naujok, Detavernier, Dattilo, Foltin, Goodyear, Cooke, Delabie & Philipsen (imec, KU Leuven, PTB and others), Journal of Micro/Nanopatterning, Materials, and Metrology 22(2), 024403 (2023), doi:10.1117/1.JMM.22.2.024403. Journal, year and DOI are taken from imec’s publication record; the copy read was the repository manuscript. A study of new absorber materials for EUV masks. It measures the optical constants of tantalum at 13.5 nm (refractive index 0.95595, absorption index 0.03481) and gives the reference it compares against: a 60 nm tantalum-based absorber that returns about 1.29% of the light with a phase shift of about 156 degrees. Those two numbers are the published case this dossier’s film-stack arithmetic was compared with; how the paper defines them was not checked. Independent of the scanner makers. *‘Evaluation of Ta-Co alloys as novel high-k EUV mask absorber’, repository copy at https://lirias.kuleuven.be/retrieve/753795*

- **US 12,038,685** — Patent US 12,038,685 (inventors, assignee and year not read). A patent on blank EUV masks. Its worked example builds the mirror from 40 alternating layers of silicon (4.5 nm) and molybdenum (2.3 nm) on a 152 mm square substrate 6.3 mm thick, with a 2.5 nm ruthenium protective layer on top. It fixes the kind of layer stack a mask calculation should assume; the calculation here uses 40 pairs and a 2.5 nm cap with slightly different layer thicknesses. Read as a search excerpt; identity incomplete. *US Patent 12,038,685, ‘Reflective mask blank for EUV lithography’, https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12038685*

- **ASML ’18 (workshop)** — ASML (slides, 2018 Source Workshop, Prague, 7 November 2018; presenter not read). ASML’s own status slides on its EUV machines and their source. For the NXE:33x0 and NXE:3400 they list a resolution of 13 nm, focus control under 60 nm, dedicated-chuck overlay under 1.4 nm and matched-machine overlay under 2.0 nm, with 140 wafers an hour shown at 246 W. The focus figure is the only published one this dossier has to set its computed depth of focus against. A vendor’s slide, read as extracted text. *‘EUV Source for Lithography’, 2018 Source Workshop, https://www.euvlitho.com/2018/S1.pdf*

- **Murakami ’09** — Murakami, Oshino, Kondo, Shiraishi, Chiba, Komatsuda, Nomura & Nishikawa (Nikon, 2009). Nikon’s report on its own full-field EUV exposure tool, EUV1, with projection optics of numerical aperture 0.25: 32 nm lines exposed by scanning on a full wafer, 25 nm resolved at the field centre, and the optics’ wavefront error improved to 0.4 nm RMS. It shows that a maker other than Zeiss built full-field optics at this aperture to within about a factor of two of production quality. A maker’s own claim; only the abstract was read. *‘Development progress of optics for EUVL at Nikon’, Proc. SPIE 7271, 72711Z (2009), doi:10.1117/12.813638*

- **Naulleau ’99** — Naulleau, Goldberg, Lee, Chang, Attwood & Bokor (Lawrence Berkeley National Laboratory, 1999). Describes the phase-shifting point-diffraction interferometer, which tests EUV optics with EUV light, and shows by a null test that its reference wave is accurate to 0.0028 waves, or 0.038 nm, within a numerical aperture of 0.082. It is the public method for measuring an assembled EUV optic to a few hundredths of a nanometre. Read as excerpts; the DOI was not confirmed. *‘Extreme-ultraviolet phase-shifting point-diffraction interferometer: a wave-front metrology tool with subangstrom reference-wave accuracy’, Applied Optics (1999), https://wp.optics.arizona.edu/jcwyant/wp-content/uploads/sites/13/2016/08/09-Bokor.pdf*

- **Goldberg ’04** — Goldberg and colleagues (Lawrence Berkeley National Laboratory, 2004). Reports at-wavelength testing and alignment of a two-mirror EUV micro-exposure optic of numerical aperture 0.3, by shearing and point-diffraction interferometry: a wavefront quality of 0.55 nm RMS, about one twenty-fourth of the wavelength. It shows the method working at an aperture above this rung’s 0.25. Read as excerpts; full author list and title not confirmed. *Proc. SPIE 5374 (2004), https://goldberg.lbl.gov/papers/Goldberg_SPIE5374_2004.pdf*

- **Taylor ’98** — Taylor, Sommargren, Sweeney & Hudyma (Lawrence Livermore National Laboratory, 1998). A national-laboratory paper that set out what EUV mirrors must achieve and where commercial polishing then stood: targets of 0.25 nm (shape), 0.20 nm (mid-scale) and 0.10 nm (fine roughness) for a four-mirror system, against delivered mirrors at 0.4, 0.22 and 0.14 nm. It also describes an interferometer whose reference wave comes from diffraction at a pinhole, so that no reference surface is needed. It is the public starting line against which later results can be read. *‘The Fabrication and Testing of Optics for EUV Projection Lithography’, report UCRL-JC-128290 Rev 2, for the ASPE 13th Annual Meeting, 1998, https://core.ac.uk/download/71182921.pdf*

- **US 8,870,396** — Kaller, Clauss & Gerhard (Carl Zeiss SMT patent, granted 2014). A Zeiss patent on the glass that EUV mirrors are made from. It asks for a blank that expands by no more than 10 parts in a billion over 15 degrees, with its zero-expansion temperature between 20 and 40 °C and varying by less than 2 degrees through the blank, and gives the change of expansion near that temperature as about +1.6 for titanium-doped quartz glass and −1.7 for glass ceramic, in parts per billion per degree. It fixes the scale of the thermal problem inside a mirror. A vendor’s patent, read as excerpts. *US Patent 8,870,396, ‘Substrates for mirrors for EUV lithography and their production’, https://patentimages.storage.googleapis.com/09/dd/52/4dfe4b90ab7657/US8870396.pdf*

- **US 8,208,200** — Mann (Carl Zeiss SMT patent; priority 2007, filed 2011). A Zeiss patent on six-mirror EUV projection systems at numerical apertures of 0.50 to 0.70 with an eight-fold reduction and a 1 × 13 mm field. All use freely shaped (not rotationally symmetric) mirrors and a mirror with a hole through it, which blocks a few percent of the pupil; stated design errors are a few hundredths of a wave. A lead for the 8 nm rung. Only the first part of the text was read; the prescription tables were not reached. *US Patent 8,208,200 B2, ‘Imaging optical system’, filed 8 Aug 2011, https://patents.google.com/patent/US8208200*

- **US 9,013,677** — Mann & Shafer (Carl Zeiss SMT patent; priority 2010, filed 2012). A Zeiss patent on EUV imaging optics including six-mirror designs at numerical aperture 0.5 with a four-fold reduction and a 2 × 26 mm field, using freely shaped mirrors, and rotationally symmetric variants at 0.3 and 0.45; every embodiment read has a blocked part of the pupil. It shows where public high-aperture designs stand. Only the first part of the text was read; the tables were not reached. *US Patent 9,013,677 B2, ‘Imaging optics, microlithography projection exposure apparatus having same and related methods’, filed 4 Sep 2012, https://patents.google.com/patent/US9013677*

- **US 8,004,755** — Mann, Shafer & Ulrich (Carl Zeiss SMT patent family; priority 2004–2005, this member granted 2011). A Zeiss patent family on high-aperture EUV optics in which the last mirrors have central holes. It prints complete design tables for eight-mirror systems with apertures from 0.5 to 0.7, all rotationally symmetric. The design of its Figure 11 (aperture 0.5, fourfold reduction, 13 mm field, stated error 0.044 of a wave, 36% of the pupil radius blocked) is the one this dossier traced. It is the only public high-aperture design found here that a simple ray tracer can check. A vendor’s patent; the table was relayed by an automated reader. *US Patent 8,004,755, ‘Catoptric objectives and systems using catoptric objectives’ (continuation of US 7,682,031), https://uspto.report/patent/grant/8004755*

- **Anderson ’19** — Anderson, Allezy, Chao, Cork et al. (Lawrence Berkeley National Laboratory, 2019). Status report on the 0.5 NA EUV micro-field exposure tool at Berkeley Lab’s synchrotron, the research tool used to test resists down to the 2 nm node: a resolution of 8 nm over a field of 200 × 30 micrometres. It shows that leading-edge feature sizes can be printed with a small-field optic outside a production scanner. Read as excerpts of the open manuscript. *Proc. SPIE 10957, 1095708 (2019), doi:10.1117/12.2516339; manuscript at https://met.lbl.gov/files/SPIE-2019-Manuscript-v01.pdf*

- **Naulleau ’15** — Naulleau, Allezy, Anderson, Cork et al. (Lawrence Berkeley National Laboratory, 2015). Poster on the same tool’s design: numerical aperture 0.5, five-fold reduction, light striking the mask at 6 degrees, a resolution limit of 8 nm, and a measured system wavefront error of 0.21 nm at the centre of the field against a specification of 0.5 nm. The optic is a two-mirror design. A conference poster with no DOI; read as excerpts. *‘Development of a high numerical aperture EUV lithography tool: the Berkeley MET5 platform’, 2015 International Symposium on EUV Lithography, poster P-LI-05, https://euvlsymposium.lbl.gov/pdf/2015/Posters/P-LI-05_Naulleau.pdf*

- **LaPedus ’21** — LaPedus (Semiconductor Engineering, 2021). Trade-press history of the EUV pellicle, the membrane that keeps dust off the mask: transmission rose from 78% to about 90% between 2016 and 2021. Light crosses it twice, so every percent is paid twice. *‘EUV Pellicles Finally Ready’, Semiconductor Engineering, 22 Mar 2021, https://semiengineering.com/euv-pellicles-finally-ready*

- **Shilov Feb ’26** — Shilov (Tom’s Hardware, 2026). Relays the Reuters interview on the 1,000 W source: about 100,000 droplets a second, three laser pulses per droplet, products around 2030, and a path to 1,500 W. A press relay; the Reuters original was not read for this dossier. *Tom’s Hardware, 24 Feb 2026, https://www.tomshardware.com/tech-industry/semiconductors/asml-makes-breakthrough-in-euv-chipmaking-tech-plans-to-increase-speed-by-50-percent-by-2030-new-1-000-watt-light-source-fires-three-lasers-at-100-000-tin-droplets-every-second*

- **ASML Jul ’26** — ASML (press release, 2026). Announces that Intel has begun volume shipments of a logic product with High-NA-exposed layers. The first production use of the 0.55 NA machine, on layers that can also be made the older way. *‘High NA EUV reaches new readiness milestone with first high-volume Logic product’, 15 July 2026, https://investor.asml.com/news-releases/news-release-details/high-na-euv-reaches-new-readiness-milestone*

- **Shilov May ’25** — Shilov (Tom’s Hardware, 2025). Reports a TSMC executive saying the company will not use High-NA machines for its A16 and A14 generations. It shows that the machine's largest potential customer judged it not yet worth its cost. *‘TSMC reiterates it doesn’t need High-NA EUV for 1.4nm-class process technology’, Tom’s Hardware, 28 May 2025, https://www.tomshardware.com/tech-industry/semiconductors/tsmc-reiterates-it-doesnt-need-high-na-euv-for-1-4nm-class-process-technology*

- **Patra ’26** — Patra, Feldmann, Neumann & Bottiglieri (Zeiss / ASML, 2026). A system study of ‘Hyper-NA’ optics with numerical aperture of at least 0.75 at the same wavelength. The paper itself was not read; this dossier knows it only through trade-press summaries, which name depth of focus as the main obstacle. *J. Micro/Nanopattern. Mater. Metrol. 25(4), 041807 (2026), doi:10.1117/1.JMM.25.4.041807*

- **TechRepublic ’25** — TechRepublic (summarising a Reuters investigation, 2025). Summarises reporting that a prototype EUV machine in Shenzhen generates EUV light but has produced no working chips, with a government target of 2028. A summary of a news investigation this dossier did not read directly. *‘Inside China’s Manhattan Project’, TechRepublic, 18 Dec 2025, https://www.techrepublic.com/article/news-china-euv-prototype/*

- **TrendForce ’26** — TrendForce (2026). Reports a Chinese company's EUV light-source prototype at more than 15 W with 5% energy stability. Company-reported figures via trade press; for scale, ASML ships a 600 W source and published 0.5% dose stability for its 250 W source of 2017–19. *TrendForce, 15 Oct 2026, https://www.trendforce.com/news/2026/10/15/news-china-unveils-90-domestic-euv-light-source-prototype-mass-production-reportedly-3-5-years-away/*

- **NIST ’26** — US Department of Commerce / NIST (2026). Announces finalised federal funding of 150 million dollars for xLight, a startup building a free-electron-laser EUV source, with a first prototype due in 2028. An official funding announcement, not a performance result. *NIST news release, 2 June 2026, https://nist.gov/news-events/news/2026/06/department-commerce-announces-finalization-chips-incentives-xlight-support*

- **KEK ’25** — KEK, Japan (press release, 2025). Describes a national programme for an accelerator-based EUV source targeting 10 kW of light from about 5 MW of electricity, enough for roughly ten scanners, with practical machines more than a decade away. A target, not a demonstration. *KEK press release, 23 May 2025, https://www.kek.jp/wp-content/uploads/2025/05/pr202505231400euv-fel.pdf*

- **Shilov Oct ’25** — Shilov (Tom’s Hardware, 2025). Reports the claims of Substrate, a US startup building an X-ray lithography machine around a particle accelerator: 12 nm features and overlay under 1.6 nm. Company claims via press; analysts quoted elsewhere call the public evidence scarce. *Tom’s Hardware, 31 Oct 2025, https://www.tomshardware.com/tech-industry/semiconductors/american-startup-substrate-promises-2nm-class-chipmaking-with-particle-accelerators-at-a-tenth-of-the-cost-of-euv-x-ray-lithography-system-has-potential-to-surpass-asmls-euv-scanners*

- **Mitsui ’24** — Mitsui Chemicals (press release, 2024). Announces a production line for carbon-nanotube pellicles specified at 92% transmission or better and survival above 1 kW of source power. A supplier's plan, not evidence of use in a fab. *Mitsui Chemicals press release, 28 May 2024, https://jp.mitsuichemicals.com/en/release/2024/2024_0528_1/index.htm*

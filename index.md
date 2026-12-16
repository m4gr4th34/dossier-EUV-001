An Open Dossier · **EUV-001**

# How ASML’s EUV Scanner Earns Its Nanometre

*Irfan Ali-Khan — Independent Researcher*

**Chapter 1 — the anatomy of a specification. Working draft, produced by an AI system and not yet reviewed by the author.** ASML specifies that its extreme-ultraviolet scanners print features 13 nm and 8 nm wide and stack each layer of a chip on the last to within a nanometre, at more than two hundred wafers an hour. This dossier asks how. It walks the machine subsystem by subsystem — the tin plasma, the mirrors, the stages, the mask and the resist — and then tests one unifying conjecture: that the precision is steered rather than built, produced while the machine runs by nested loops that measure an error and cancel it. Physics confirmed by independent laboratories is asserted plainly. Numbers that come only from ASML, Zeiss or the press that relays them are attributed and marked REPORTED. The conjecture itself is marked OPEN-UNVERIFIED, because the papers that hold its quantitative core could not be opened. Where sources ran out, a late section asks instead whether the unverified numbers are the size that physics allows, A second chapter, on its own page, begins to work out what a machine that reaches the same result would have to be. The arithmetic on this page is declared once and recomputed by a script each time the page changes; the script checks the sums, not the inputs. **Don't trust this paper — run it.**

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
- [PASS] First rung: 10 ms for the ramp and 16 ms of settling are the 26 ms the throughput budget books
- [PASS] First rung: 0.92 nm of uncooled wafer heating is 78% of the overlay target
- [PASS] First rung: 0.1763 J found against 0.1820 J delivered is 3% short
- [PASS] First rung: six mirrors with 0.13 nm of mid-scale roughness scatter 8.8% of the light
- [PASS] First rung: with 0.10 nm they scatter 5.2%
- [PASS] First rung: a range of 140 nm is a half-range of 70
- [PASS] First rung: focus errors of 46 nm use 65% of it
- [PASS] First rung: a range of 90 nm is less than the 92 the focus budget needs
- [PASS] First rung: 1.18 thousandths of slide over 46 nm of focus is 0.054 nm
- [PASS] First rung: the ends of a 26 mm arc of radius 30 mm are turned by 26 degrees
- [PASS] First rung: two machines then differ by 0.9 nm at the least
- [PASS] First rung: and 1.0 nm at the most
- [PASS] First rung: to fit one share of the budget the mirrors would need about 0.012 nm
- [PASS] First rung: the six unheated mirrors would swing by 0.34 nm, about ten times the allowance for heat
- [PASS] First rung: and by 5.1 nm at the upper loads, 146 times
- [PASS] First rung: the first mirror’s share is 0.020 nm
- [PASS] First rung: 0.11 watts of 5.9, which is 2 percent
- [PASS] First rung: at 2.4 nm per percent, 0.02 nm is one part in 12,000
- [PASS] First rung: 0.035 nm of glass and 0.02 nm of coating make a 0.04 nm mirror
- [PASS] First rung: a coating tuned across it is 13 nm thicker at one edge
- [PASS] First rung: the sharpness budget with coatings still adds up to 0.23 nm
- [PASS] First rung: split three ways and measured across 234 mm, that is 6 pm for each sensor
- [PASS] First rung: over half a metre at 20 billionths per degree, 8 pm is 0.8 thousandths of a degree
- [PASS] First rung: a lot of 25 wafers takes 11 minutes
- [PASS] First rung: free-molecular hydrogen at 5 Pa carries 22 watts per square metre per degree
- [PASS] First rung: at 400 Pa a 0.1 mm gap carries about 890
- [PASS] First rung: so the plates sit 11 degrees below the wafer
- [PASS] First rung: with the offset alone it would be up to 1.2 nm
- [PASS] Blueprint: 50,000 pulses a second for 5 thousandths of a second is 250 pulses
- [PASS] Blueprint: and for 6.6 thousandths, 330
- [PASS] First rung: three standard deviations of 0.183 nm is 0.55 nm for each machine
- [PASS] First rung: and of 0.198 nm, 0.59 nm
- [PASS] First rung: between two machines that is 0.77 nm
- [PASS] First rung: to 0.84 nm
- [PASS] First rung: thirteen rows add up, as independent errors do, to 0.59 nm
- [PASS] First rung: or to 1.96 nm if they simply added
- [PASS] First rung: two layers on the same machine differ by 0.83 nm
- [PASS] First rung: 0.8 nm scaled by line width is 1.05 nm
- [PASS] First rung: so on one machine the budget closes with 21 percent to spare
- [PASS] First rung: with the allowances as they stood it came to 0.97 nm
- [PASS] First rung: mirror drift of 0.20 nm asks for sensors steady to 4 pm
- [PASS] First rung: 11 nm of mask height is 0.19 nm at the wafer
- [PASS] First rung: between two machines the total is 1.14 nm at the least
- [PASS] First rung: and 1.18 nm at the most
- [PASS] First rung: 1.30 watts against the 1.28 needed is a margin of 1.5 percent
- [PASS] First rung: counted as margin the reserve puts 1.56 watts on the wafer
- [PASS] First rung: 22 percent more than the requirement needs
- [PASS] First rung: below 54 percent the requirement is missed
- [PASS] First rung: 195 against a reported 220 is 11 percent low
- [PASS] First rung: as wrong for this design, 121 wafers an hour, not 136
- [PASS] First rung: a steepness of 2.0 means 0.17 nm of line width for each percent of dose
- [PASS] First rung: sharpness uses 0.23 nm of 0.30, which leaves 22 percent
- [PASS] First rung: focus uses 46 nm of 70, which leaves 35 percent
- [PASS] First rung: an arc of radius 30 mm across a 26 mm field trails by 2.96 mm
- [PASS] First rung: a scan of 36.96 mm at 1.30 watts gives 130 wafers an hour, not 136
- [PASS] First rung: the same formula with a 34 mm scan gave 136
- [PASS] First rung: 135 wafers an hour at the true scan length needs 1.39 watts
- [PASS] First rung: 1.39 watts is 7 percent more than 1.30
- [PASS] First rung: the whole source reserve, 1.56 watts, gives 143 wafers an hour
- [PASS] First rung: a change of magnification moves the strip's ends across the scan 4.4 times as far as it bows them
- [PASS] First rung: across the scan, 0.26 nm per machine is 1.1 nm between two
- [PASS] First rung: across the scan, 0.31 nm per machine is 1.3 nm between two
- [PASS] First rung: 0.57 nm per machine gives 1.16 nm between two
- [PASS] First rung: 0.64 nm per machine gives 1.22 nm between two
- [PASS] First rung: 0.22 nm per machine gives 0.89 nm between two
- [PASS] First rung: 0.67 nm per machine gives 1.26 nm between two
- [PASS] First rung: without the bow, 0.27 nm at one standard deviation gives 1.4 nm between two
- [PASS] First rung: the one-machine margin is 20.7 percent
- [PASS] First rung: one row of 0.20 nm grown to 0.215 breaks the one-fifth rule
- [PASS] First rung: the three heat rows added as one give 1.01 nm
- [PASS] First rung: heat rows, the two tables and mirrors with frame added as groups give 1.12 nm
- [PASS] First rung: 0.38 nm at one standard deviation is more than a nanometre at three
- [PASS] First rung: 148 wafers an hour against 135 is 10 percent
- [PASS] First rung: 143 wafers an hour against 135 is 6 percent
- [PASS] First rung: 33 mm of field, 1 mm of strip and 2.96 mm of arc make a scan of 36.96 mm
- [PASS] First rung: a field takes 246 thousandths of a second
- [PASS] First rung: 1.29 watts at the wafer gives 130 wafers an hour
- [PASS] First rung: the reserve is a fifth in watts
- [PASS] First rung: 143 wafers an hour against 130 is a tenth
- [PASS] First rung: a table at 30 m/s2 gives 137 wafers an hour at the same light
- [PASS] First rung: 166 against a reported 220 is 24 percent low
- [PASS] First rung: six mirrors with 0.098 nm of mid-scale roughness scatter 5 percent
- [PASS] First rung: at 0.10 nm they scatter 5.2 percent
- [PASS] First rung: a 4 nm blur takes a steepness of 2.16 to 1.92
- [PASS] First rung: 17 nm lines over 34 nm lines, 0.07 nm of fixed error leaves 0.83 nm
- [PASS] First rung: 17 nm lines over a coarse feature, 0.50 nm of fixed error gives 0.97 nm
- [PASS] First rung: with 0.58 nm of fixed error it is 1.01 nm
- [PASS] First rung: heat rows, mirrors with frame and the focus rows each added as a group give 1.05 nm
- [PASS] First rung: half of the three heat rows in quadrature is 0.15 nm
- [PASS] First rung: across the scan, thirteen rows give 0.87 nm on one machine
- [PASS] First rung: 0.87 nm of 1.05 leaves 17 percent
- [PASS] First rung: across the scan at the lower heat loads, 0.75 nm
- [PASS] First rung: across the scan without the scale measured, 1.42 nm
- [PASS] First rung: across the scan with the heat rows together, 1.27 nm
- [PASS] First rung: a lot of 25 wafers at 130 an hour is 11.5 minutes
- [PASS] First rung: the simple count of a half-clear mask of lines gives 35 percent
- [PASS] First rung: 32 percent is 0.64 of the heat assumed for a mask passing half its light
- [PASS] First rung: glass of 1.31 W/m.K, 2210 kg/m3 and 767 J/kg.K has a diffusivity of 0.77 mm2/s
- [PASS] First rung: the first mirror's largest response is a tenth above its settled one
- [PASS] First rung: the third mirror's largest response is two fifths above its settled one
- [PASS] First rung: 0.05 watts of 2.61 is 1.9 percent
- [PASS] First rung: across the scan with the reworked heat rows, 0.74 nm on one machine
- [PASS] First rung: 0.74 nm of 1.05 leaves 29 percent
- [PASS] First rung: with the scale measured once a lot, 0.96 nm
- [PASS] First rung: a step of 0.8 watts on the first mirror changes its surface by 0.08 nm
- [PASS] First rung: by the rigorous count a half-clear mask of lines keeps 32 percent of its light in the pupil
- [PASS] First rung: one pole gets a quarter more light than the other
- [PASS] First rung: coarse features are covered up to 28 percent clear, twice the weaker pole's share
- [PASS] First rung: a third of the 0.035 nm figure allowance is about 0.012 nm
- [PASS] First rung: an aperture of 0.082 is a third of 0.25
- [PASS] First rung: 15 tests at a wall and 11 on ordinary instruments are the 26
- [PASS] First rung: 15 of 26 is more than half
- [PASS] First rung: shared causes together along the scan give 1.054 nm
- [PASS] First rung: shared causes together across the scan give 1.037 nm
- [PASS] First rung: the one-machine target is 1.046 nm
- [PASS] First rung: 130.4 wafers an hour is 0.3 percent above 130
- [PASS] First rung: the reserve is worth about 10 percent in wafers an hour
- [PASS] First rung: a fifth more heat takes the lens error from 0.23 nm to between 0.30 and 0.31
- [PASS] First rung: the speed claim leaves 0.08 seconds per wafer
- [PASS] First rung: one second more per wafer means 126 wafers an hour
- [PASS] First rung: fine lines over a coarse feature with shared causes, 1.17 nm at the least
- [PASS] First rung: and 1.20 nm at the most
- [PASS] First rung: 1.17 nm is 12 percent over the target
- [PASS] First rung: 1.20 nm is 15 percent over the target
- [PASS] First rung: a 36 nm pitch is lines 18 nm wide
- [PASS] First rung: 3.0 nm of overlay at a 15 nm half-pitch is a fifth
- [PASS] First rung: five times 2.4 nm is the 12 nm half-pitch, a fifth as well
- [PASS] First rung: by the same ratio 3.4 nm at 17 nm
- [PASS] First rung: a 41 percent machine share of 3.4 nm is 1.4 nm
- [PASS] First rung: a 64 percent share is 2.2 nm
- [PASS] First rung: the real case has 19.8 percent to spare under the proposed 1.5 nm at the least
- [PASS] First rung: and 22.2 percent at the most
- [PASS] First rung: with the unlike-pattern figure a tenth higher, 18 percent at the least
- [PASS] First rung: and 21 percent at the most
- [PASS] First rung: with the two tables together as well, 16 percent at the least
- [PASS] First rung: and 18 percent at the most
- [PASS] First rung: two machines across the scan with shared causes, a third to spare under 2.5 nm at the least
- [PASS] First rung: two machines along the scan at the published spectra, a half to spare at the most
- [PASS] First rung: 125 wafers an hour would leave 1.2 seconds per wafer
- [PASS] First rung: three heated zones carry about twice the heat of the two spots
- [PASS] First rung: a uniform flood carries about fifteen times the present heat
- [PASS] First rung: two spots need each zone’s light known to 1.55 percent
- [PASS] First rung: three zones need each zone’s light known to 0.67 percent
- [PASS] First rung: a row for the glass temperature takes the wavefront total from 0.234 to 0.236 nm
- [PASS] First rung: cooling 15 mm under the surface loosens zone steadiness about eightfold
- [PASS] First rung: the source’s reserve gives 1.56 W at the wafer
- [PASS] First rung: 1.56 W asks the wafer table for 0.30 m/s
- [PASS] First rung: 167 pulses land on each point at the reserve
- [PASS] First rung: the dose budget at the reserve is 0.41 of 0.5 percent, 17 percent to spare
- [PASS] First rung: each cooling plate removes 12,000 W/m² at the reserve
- [PASS] First rung: 2.45 s to spare in each wafer at the reserve
- [PASS] First rung: the slow measurement leaves 138.7 wafers an hour at the reserve
- [PASS] First rung: the quick measurement takes the design level to 129.8 wafers an hour
- [PASS] First rung: about 94,000 photons place a 34 nm fringe to 0.05 nm
- [PASS] First rung: a margin and a reserve of a fifth each ask the source for 360 W
- [PASS] First rung: three missing rows take the shared-cause overlay along the scan from 1.054 to 1.079 nm
- [PASS] First rung: and across the scan from 1.037 to 1.062 nm
- [PASS] First rung: identical layers are then 3 percent over the strict target
- [PASS] First rung: 17 nm lines over contacts reach 1.14 nm at the low end
- [PASS] First rung: and 1.18 nm at the high end
- [PASS] First rung: that leaves 21 percent under the proposed 1.5 nm
- [PASS] First rung: 17 nm lines over a coarse feature reach 2.34 nm
- [PASS] First rung: the earlier coarse-feature figure was about three and a half times too small
- [PASS] First rung: a mask written for the machine leaves 1.08 nm
- [PASS] First rung: two machines with identical layers reach 1.39 nm
- [PASS] First rung: a published absolute mirror test is about seventeen times coarser than 0.012 nm
- [PASS] First rung: the best overlay instrument read is three times short of 0.10 nm
- [PASS] First rung: 4 pm is two and a half times inside a laboratory’s stated 10 pm
- [PASS] First rung: half of two heat rows of 0.20 nm in quadrature is 0.14 nm
- [PASS] First rung: a quiet floor still moves about 100 nm at ten cycles a second
- [PASS] First rung: the illuminator’s five requirements multiply to 0.715
- [PASS] First rung: that leaves 8 percent over the 66 percent allocated
- [PASS] First rung: the heaters must supply 21.6 W of absorbed heat
- [PASS] First rung: 54 W of infrared shone if 40 percent is absorbed
- [PASS] First rung: a quarter of a percent of the reflected infrared may reach the wafer
- [PASS] First rung: the first mirror’s coolant warms 126 mK at a litre a minute
- [PASS] First rung: 3.7 litres a minute keeps the rise to half the 69 mK trim
- [PASS] First rung: the mask at the reserve moves its pattern by up to 0.69 nm
- [PASS] First rung: the eighth review's 20 findings, six major, eleven moderate, three minor
- [PASS] First rung: with the two tables added together the claimed pair has 17.4 percent to spare at the least
- [PASS] First rung: and 19.8 percent at the most
- [PASS] First rung: by its printed edges the coarse feature puts the pair at 1.19 nm at the least
- [PASS] First rung: and 1.22 nm at the most
- [PASS] First rung: 1.22 nm leaves 18 percent under the proposed 1.5 nm
- [PASS] First rung: 1.19 nm leaves 20 percent
- [PASS] First rung: 1.19 nm is 14 percent over the strict target
- [PASS] First rung: lines under two poles over contacts under four, 1.58 nm at the least
- [PASS] First rung: and 1.74 nm at the most
- [PASS] First rung: the fixed difference between the two settings, 1.16 to 1.36 nm at three sigma
- [PASS] First rung: its upper end
- [PASS] First rung: a fifth under 1.5 nm lets the fixed term be 0.52 nm
- [PASS] First rung: measured to 0.3 nm the pair is 1.12 nm
- [PASS] First rung: which leaves 25 percent under 1.5 nm
- [PASS] First rung: 1.18 nm with the two tables added together
- [PASS] First rung: which leaves 21 percent
- [PASS] First rung: counted by cause, the changing errors along the scan come to 1.23 nm
- [PASS] First rung: that is 17 percent over the strict target
- [PASS] First rung: and leaves 18 percent under the proposed 1.5 nm
- [PASS] First rung: across the scan the same count gives 1.14 nm
- [PASS] First rung: the pair corrected at 17 points to 0.3 nm, 1.27 nm
- [PASS] First rung: which is 16 percent inside 1.5 nm
- [PASS] First rung: for a fifth the changing errors must fall by 5.6 percent
- [PASS] First rung: the hand-over derived, 0.05 nm for a quarter of a metre
- [PASS] First rung: and 0.10 nm for half a metre
- [PASS] First rung: the two tables as booked between two layers, 0.54 nm
- [PASS] First rung: with the tables' simulated difference the changing errors fall to 1.12 nm
- [PASS] First rung: that is 25 percent under the proposed 1.5 nm
- [PASS] First rung: and still 7 percent over the strict target
- [PASS] First rung: the corrected pair then at 1.17 nm
- [PASS] First rung: which is 22 percent inside 1.5 nm
- [PASS] First rung: if the mass error reverses, the changing errors are 1.33 nm
- [PASS] First rung: a hundredth of a percent of the wafer table's 20 kg, in grams
- [PASS] First rung: and of the mask table's 10 kg
- [PASS] First rung: each corner of the pupil takes 3.1 percent of a bare mirror's light from dense contacts
- [PASS] First rung: the contact layer's light is about 40 percent of a half-clear line mask's
- [PASS] First rung: what the three heat rows share, 0.07 nm
- [PASS] First rung: the heat group split, 0.31 nm in one exposure
- [PASS] First rung: with the split and the mass condition the changing errors are 0.97 nm
- [PASS] First rung: inside the strict target by 8 percent
- [PASS] First rung: the corrected pair then at 1.02 nm at the most
- [PASS] First rung: inside the strict target by 3 percent
- [PASS] First rung: a contact layer at 30 mJ/cm2 with the reserve spent, 115.5 wafers an hour before its measurements
- [PASS] First rung: and 83.7 wafers an hour at 50 mJ/cm2
- [PASS] First rung: 130 wafers an hour at 30 mJ/cm2 asks the source for about 380 W at the least
- [PASS] First rung: four poles of radius 0.18 fill 13 percent of the pupil
- [PASS] First rung: an assumed 0.2 mm plasma fits the four poles four times over
- [PASS] First rung: the image moves 3.2 times as far as a 0.3 m carrier of the last mirror bends
- [PASS] First rung: by the square-root rule a 500 Hz carrier must become a 900 Hz one
- [PASS] First rung: the per-wafer measurement restated, 0.16 s at best
- [PASS] First rung: and 0.84 s with one detector pair at three positions
- [PASS] First rung: table rows at nine exposures in ten put the changing errors at 1.25 nm along the scan
- [PASS] First rung: with the mass condition, 1.12 nm along the scan over forty exposures
- [PASS] First rung: and 1.11 nm across the scan
- [PASS] First rung: at the isolation first proposed, 1.18 nm even with the mass condition
- [PASS] First rung: 24 of the 32 build tests stop at a wall, three quarters
- [PASS] First rung: one field takes 221 ms at 0.30 m/s
- [PASS] First rung: heat matched within 2.1 percent at 1.56 W is 0.033 W
- [PASS] First rung: 3.0 mW is about a thousandth of the 2.5 W a zone carries
- [PASS] First rung: a mask height of 16 nm in place of 11 raises its row by 45 percent
- [PASS] First rung: overlay by cause, summed group by group, 1.12 nm along the scan
- [PASS] First rung: and 1.11 nm across it
- [PASS] First rung: the corrected pair, 1.17 nm along the scan
- [PASS] First rung: and 1.15 nm across it
- [PASS] First rung: ten of the sixteen overlay rows are allowances
- [PASS] First rung: on the other wafer table the changing errors are about 1.18 nm, not 1.12
- [PASS] First rung: with the field scanned the other way the changing errors are about 1.19 nm
- [PASS] First rung: with the mass error reversed the changing errors are about 1.35 nm
- [PASS] First rung: at three standard deviations the changing errors are about 1.14 nm
- [PASS] First rung: with the calibration counted as an offset the pair of layers is about 1.43 nm
- [PASS] First rung: that pair is about 5 percent inside the proposed 1.5 nm
- [PASS] First rung: with 0.5 nm of mask placement in place of the 0.3 nm the pair is about 1.23 nm
- [PASS] First rung: against 1.4 nm the changing errors keep just under a fifth
- [PASS] First rung: frame temperature and mask seating at twice their size give about 1.32 nm
- [PASS] First rung: heater zones must be steady to about 1.2 mW if the six mirrors add linearly
- [PASS] First rung: booked without the mass condition, identical layers are about 12 percent inside the 1.4 nm requirement
- [PASS] First rung: at three standard deviations identical layers are about 19 percent inside 1.4 nm
- [PASS] First rung: the pair with its calibration as an offset is about 2 percent outside 1.4 nm
- [PASS] First rung: on the other wafer table identical layers are about 41 percent inside 2.0 nm
- [PASS] First rung: two machines with offset and rotation corrected are expected near 1.66 nm
- [PASS] First rung: two machines with a bow corrected as well are expected near 1.43 nm
- [PASS] First rung: 300 W of the source is used when the wafer receives 1.56 W
- [PASS] First rung: a 360 W source then has a fifth in reserve
- [PASS] First rung: with that reserve the illuminator may pass 55 percent instead of 66
- [PASS] First rung: 360 W asks for about 31 kW of laser at the 2019 efficiency
- [PASS] First rung: 1.56 W at the wafer is at most about 19 percent more than 130 wafers an hour needs
- [PASS] First rung: a full fifth of margin at the slow end needs about 1.65 W at the wafer
- [PASS] First rung: and a source of about 380 W
- [PASS] First rung: with their response measured before each lot the two tables differ by about 0.20 nm between two layers
- [PASS] First rung: the changing errors are then about 1.12 nm along the scan
- [PASS] First rung: which is just under a fifth inside 1.4 nm
- [PASS] First rung: with a drift during the lot the two tables differ by about 0.26 nm
- [PASS] First rung: and the changing errors are about 1.13 nm, 19 percent inside
- [PASS] First rung: across the scan the changing errors are about 1.11 nm
- [PASS] First rung: four calibration moves leave about one and a half parts in a million at three standard deviations
- [PASS] First rung: in the worst case of the same-table rule a layer at the ceiling still makes about 132 wafers an hour
- [PASS] First rung: about 1.13 nm of errors fixed to one table would fit before a fifth is lost under 2.0 nm
- [PASS] First rung: the fine lines' poles sit at 0.79 of the pupil's radius
- [PASS] First rung: one setting for both layers needs its poles within 0.61 of the pupil's radius across the scan
- [PASS] First rung: such poles can be no larger than 0.06 of the pupil's radius
- [PASS] First rung: four such poles fill 1.4 percent of the pupil
- [PASS] First rung: contacts laid out for the lines' poles need a spacing of about 89 nm
- [PASS] First rung: two masks each placed to 1 nm at the mask are 0.35 nm at the wafer
- [PASS] First rung: the uncorrected pair on the finished wafer is at most about 1.81 nm along the scan
- [PASS] First rung: which is about 28 percent inside the machine's 2.5 nm
- [PASS] First rung: across the scan the uncorrected pair is at most about 1.92 nm, 23 percent inside
- [PASS] First rung: that leaves about 2.9 nm of the 3.5 nm for what is not modelled
- [PASS] First rung: corrected in the mask with the measurement as an offset the pair is at most about 1.59 nm
- [PASS] First rung: scored as a machine figure the corrected pair is still about 10 percent outside 1.4 nm
- [PASS] First rung: a mismatch of 2.1 percent between the wafer's heat and its removal moves the pattern about 0.017 nm
- [PASS] First rung: through the brightness of the light the three heat entries share about 0.03 nm
- [PASS] First rung: added whole, the three heat entries were 0.72 nm between two layers
- [PASS] First rung: three entries that follow the frame's temperature can differ by 0.63 nm between two layers
- [PASS] First rung: the old rule gave those three entries 0.57 nm
- [PASS] First rung: one wafer is 4 percent of a lot by time
- [PASS] First rung: as the design stood the rebuilt budget keeps 19.8 percent, not a fifth
- [PASS] First rung: with the image re-zeroed at every wafer it is expected to keep about 38 percent along the scan
- [PASS] First rung: and about 47 percent across it
- [PASS] First rung: with every slow state at its limit about 22 percent
- [PASS] First rung: with two judgements refused at once about 10 percent, not a fifth
- [PASS] First rung: the first tally of the rebuilt budget was about 5.5 percent optimistic
- [PASS] First rung: water at 3.7 litres a minute in one 5 mm channel runs at a Reynolds number near 15,700
- [PASS] First rung: two wafer tables each calibrated to 0.20 and 0.10 nm differ by 0.32 nm
- [PASS] First rung: with three rows added the wavefront budget comes to 0.236 nm
- [PASS] First rung: which keeps about 21 percent of the 0.30 nm allowed
- [PASS] First rung: the focus budget keeps about 35 percent of 70 nm
- [PASS] First rung: a 360 W source is a fifth above the 300 W the ceiling uses
- [PASS] First rung: the ceiling of 1.56 W is 14 to 19 percent above the light that 130 wafers an hour need
- [PASS] First rung: at most 19 percent above it
- [PASS] First rung: one more reading of a tenth of a second takes 137.0 wafers an hour to 136.5
- [PASS] First rung: against 2.0 nm the pair of layers keeps about 13 percent at its high end
- [PASS] First rung: and about 21 percent at its low end, so not a fifth throughout
- [PASS] First rung: marks and circuit patterns sit apart by about 1.2 nm at the least
- [PASS] First rung: and about 1.5 nm at the most
- [PASS] First rung: positioned from marks the pair comes to 2.0 nm at the least
- [PASS] First rung: and 2.4 nm at the most
- [PASS] First rung: with calibration and readings counted 130 wafers an hour need 1.33 W at the least
- [PASS] First rung: and 1.40 W at the most
- [PASS] First rung: the ceiling of 1.56 W is about 17 percent above the least of those
- [PASS] First rung: and about 11 percent above the most
- [PASS] First rung: 60 W held back of a 360 W source is a sixth of it
- [PASS] First rung: a wavefront budget of 0.2364 nm is 0.0036 nm inside a fifth of 0.30 nm
- [PASS] First rung: ten billionths of a radian of turn moves the end of a 26 mm strip by 0.13 nm
- [PASS] First rung: one idle slot in a lot of 25 costs about 1.1 s a wafer
- [PASS] First rung: with the marks' error measured once on circuit patterns the pair is expected at 1.9 nm at the least
- [PASS] First rung: and 2.1 nm at the most, outside 2.0 nm
- [PASS] First rung: with the profile written into a mask the pair is expected at 1.4 nm at the least
- [PASS] First rung: and 1.5 nm at the most
- [PASS] First rung: which leaves 23 percent to spare under 2.0 nm at the worst
- [PASS] First rung: and 19 percent under 1.9 nm, short of a fifth
- [PASS] First rung: for a fifth under 2.0 nm the fixed difference may be at most 0.55 nm
- [PASS] First rung: across the scan the pair is expected at 1.9 nm at the least before the profile is corrected
- [PASS] First rung: and 2.2 nm at the most
- [PASS] First rung: the best of five marks is 8.4 nm per nanometre of coma from the lines
- [PASS] First rung: sixty marks each read to 1 nm place the wafer grid to 0.22 nm on average
- [PASS] First rung: and to 0.29 nm at the wafer's edge
- [PASS] First rung: the 0.20 nm carried before would take 75 such marks
- [PASS] First rung: 15 nm of mask height moves the image 0.25 nm at the wafer
- [PASS] First rung: with the rows as read, layers printed alike keep 27 percent under 1.4 nm when the image is re-zeroed at every wafer
- [PASS] First rung: and 2 percent when it is re-zeroed once a lot
- [PASS] First rung: with the rows as read the corrected pair is expected at 1.7 nm at the most
- [PASS] First rung: which leaves 17 percent under 2.0 nm, short of a fifth
- [PASS] First rung: for a fifth the changing errors of unlike layers may be at most 1.08 nm in that case
- [PASS] First rung: the mask-clamping figure of a 2011 tool is 6.6 times the 0.10 nm the budget carries
- [PASS] First rung: with every per-wafer cost and slow readings, 130 wafers an hour needs 1.40 W at the wafer
- [PASS] First rung: and 1.53 W if one table slot idles a lot
- [PASS] First rung: of the 1.56 W ceiling as reviewed that leaves under 2 percent
- [PASS] First rung: a fifth to spare in that case needs a ceiling of 1.92 W
- [PASS] First rung: which is a source of 369 W
- [PASS] First rung: a 370 W source gives 1.92 W at the wafer
- [PASS] First rung: and leaves 20 percent in the worst case counted
- [PASS] First rung: the wafer then moves at 0.37 m/s under the strip
- [PASS] First rung: and 135 pulses land on each point where 167 did
- [PASS] First rung: the drive laser for 370 W at the 2019 efficiency is 32 kW
- [PASS] First rung: 15 nm of mask height moves the pattern 0.25 nm at the wafer
- [PASS] First rung: the example mask’s 0.31 nm at 6 degrees is 11.8 nm of height
- [PASS] First rung: front and back together leave 8.1 nm, as half of peak to valley
- [PASS] First rung: which is 0.14 nm at the wafer in this design
- [PASS] First rung: two sensors 0.3 m apart resolve 0.5 nrad of table yaw, 0.007 nm at the field’s edge
- [PASS] First rung: 71 nrad of tilt through a 0.5 mm arm is 0.035 nm
- [PASS] First rung: the smaller measured motor ripple is 12 times the fine stage’s allowance
- [PASS] First rung: and the larger is 110 times it
- [PASS] First rung: the pair along the scan keeps 21 percent of 2.0 nm at its upper figure
- [PASS] First rung: and across the scan 29 percent
- [PASS] First rung: with the tables’ row doubled the best case along the scan keeps 14 percent
- [PASS] First rung: eleven mirrors each one percent down pass 89.5 percent of the light
- [PASS] First rung: which leaves 1.72 W of the 1.924 W ceiling
- [PASS] First rung: and 11 percent to spare in the worst case counted
- [PASS] First rung: a fifth to the end of life asks the source for 413 W
- [PASS] First rung: a 415 W source needs a 36 kW laser at the 2019 efficiency
- [PASS] First rung: a membrane passing 83 percent, crossed twice, leaves 1.33 W
- [PASS] First rung: filling 13.3 percent where 20 is free of loss keeps 67 percent
- [PASS] First rung: a voice coil 0.1 mm off centre, followed to 8 micrometres, varies by 83 ppm
- [PASS] First rung: the dose budget can take 0.35 percent from the source
- [PASS] First rung: 135 raw pulses at 3 percent each average to 0.78 percent
- [PASS] First rung: the published sensor figure is 2.6 times what the pair can take
- [PASS] First rung: and 9.6 times the reading the design carried
- [PASS] First rung: 0.99 nm at the mask is a quarter of a nanometre at the wafer
- [PASS] First rung: sixteen channels of 5 mm at 5.8 litres a minute run at a Reynolds number near 1,500
- [PASS] First rung: an estimate of mean plus three standard deviations from 40 exposures scatters by 0.37 of one standard deviation
- [PASS] First rung: so the wafer table’s mark sits at 0.118 nm where the model expects 0.111
- [PASS] First rung: a machine at 1 particle per 10,000 wafers adds 9 or fewer in 50,000 wafers 97 times in a hundred
- [PASS] First rung: with a sensor at 0.167 nm the scale row across the scan is 0.22 nm
- [PASS] First rung: 0.15 nm over 0.5 m at 20 parts per billion a kelvin is 15 mK
- [PASS] First rung: and 8 pm over the same length is 0.8 mK
- [PASS] First rung: layers printed alike must show 1.12 nm or less to keep a fifth of 1.4 nm
- [PASS] First rung: the checker now notices 38 of the reviewer’s 48 changes that still find their text, 79 percent
- [PASS] First rung: of the 12 things the claim rests on, 10 have no design
- [PASS] First rung: 17 of the overlay budget’s 34 rows are picked sizes, one half
- [PASS] First rung: the pair at 1.579 nm is 21 percent inside 2.0 nm
- [PASS] First rung: and 16.9 percent inside 1.9 nm, not a fifth
- [PASS] First rung: on the other wafer table, 0.917 nm and 0.316 nm in quadrature are 0.97 nm
- [PASS] First rung: the one published reading, 0.43 nm, is 2.6 times the 0.167 nm the pair needs
- [PASS] First rung: the wavefront total, 0.2368 nm, is 0.0032 nm inside a fifth under 0.30 nm
- [PASS] First rung: in the worst case counted, 1.534 W needed of 1.924 W leaves 20 percent
- [PASS] First rung: a layer at 30 mJ/cm2 gets the scan speed of one at 20 mJ/cm2 at two thirds of the light: 1.283 W
- [PASS] First rung: the mask-height row is carried 2.3 percent above its own conversion
- [PASS] First rung: if 0.43 nm is what averaging ten wafers leaves, one reading of the image sensor is about 1.36 nm
- [PASS] First rung: that is about eight times the 0.167 nm the pair of layers needs of one reading
- [PASS] First rung: about 66 readings would have to be averaged to bring 1.36 nm down to 0.167 nm
- [PASS] First rung: the illuminator's four factors other than steering multiply to about 0.715
- [PASS] First rung: with poles filling 13.3 percent of the pupil where 20 percent is free of loss, the illuminator passes about 48 percent
- [PASS] First rung: the ceiling at the wafer with 370 W then falls from 1.924 W to about 1.39 W
- [PASS] First rung: that is short of the 1.452 W needed in the worst listed case by about 4 percent
- [PASS] First rung: if 1 percent of reflectivity is one point, eleven reflections keep about 85 percent
- [PASS] First rung: the pair's fifth under 2.0 nm is 0.021 nm deep
- [PASS] First rung: the machine's part of the pair at 1.124 nm leaves 19.7 percent under 1.4 nm, not a fifth
- [PASS] First rung: the eleventh review made 20 findings: 7 major, 10 moderate and 3 minor
- [PASS] First rung: 24 claims of the chapter keep the caveated label after seven more were lowered
- [PASS] First rung: two beams of 17 nm lines sit 1.588 pupil radii apart
- [PASS] First rung: the overlap of the pupil with itself shifted by one order, taken twice, fills about 22 percent of the whole pupil
- [PASS] First rung: four round poles of radius 0.2236 fill a fifth of the pupil
- [PASS] First rung: eleven reflections each losing one part in a hundred lose 10.5 percent of the light
- [PASS] First rung: a fresh machine reaches its 1.924 W ceiling with 370 W of the 415 W source
- [PASS] First rung: at the ceiling of 1.924 W the worst listed need of 1.534 W leaves 20.3 percent to spare
- [PASS] First rung: at the low end of the inferred share the wafer gets 1.82 W at the end of the mirrors' life
- [PASS] First rung: that leaves 15.7 percent over the worst listed need, not a fifth
- [PASS] First rung: for a fifth to spare the illuminator must pass 65.5 percent of what the reflections leave
- [PASS] First rung: with the old contact poles the wafer would get about 1.25 W at the end of the mirrors' life
- [PASS] First rung: if 0.43 nm is what is left after ten wafers are averaged, one reading is about 1.36 nm
- [PASS] First rung: two layers each aligned to 1.36 nm would differ by 1.92 nm from that alone
- [PASS] First rung: 0.58 nm at about 30 percent of a scanner's overlay puts that overlay near 1.9 nm
- [PASS] First rung: a state crossing its bound in a lot of 25 wafers leaves a ten-wafer average 0.36 of the bound behind, 0.56 with the fifth allowed inside a wafer
- [PASS] First rung: 1.294 nm is inside the 1.4 nm requirement by 7.6 percent
- [PASS] First rung: 1.334 nm across the scan is inside it by 4.7 percent
- [PASS] First rung: a fifth to spare under 1.4 nm means 1.12 nm
- [PASS] First rung: a reading good to 0.61 nm is 2.2 times better than 1.36 nm
- [PASS] First rung: frame bounds at 0.35 of those carried ask sensors steady to 2.1 pm
- [PASS] First rung: sixteen plate marks at 1.0 nm each average to 0.25 nm and take 2.24 s
- [PASS] First rung: ten readings a wafer with a three-detector plate take 0.79 s
- [PASS] First rung: a rate of one in twenty measured on 500 simulated tests has a standard error of about 1 percent
- [PASS] First rung: the wafer table's figure on a thousand seeds, 0.128 nm, is 15 percent above the 0.111 nm of thirty seeds
- [PASS] First rung: after the sideways step the figure rises from 0.094 to 0.130 nm, by 38 percent
- [PASS] First rung: the tables' row across the scan rises from 0.201 to 0.255 nm, by 27 percent
- [PASS] First rung: replacing a row of 0.201 nm by 0.255 nm in a total of 1.334 nm gives 1.343 nm
- [PASS] First rung: 1.343 nm is inside the 1.4 nm requirement by 4.1 percent
- [PASS] First rung: 1.295 nm along the scan is inside it by 7.5 percent
- [PASS] First rung: the adopted wafer-table mark of 0.149 nm is 16 percent above the model's 0.128 nm
- [PASS] First rung: a run of 0.93 ms in place of 0.16 s is about 170 times faster
- [PASS] First rung: changing errors of 1.393 nm and two masks at 0.354 nm add in quadrature to 1.437 nm
- [PASS] First rung: with the device measurement's 0.3 nm as an offset that is about 1.74 nm, with no fixed difference at all
- [PASS] First rung: a whole pair of 1.844 nm is inside 2.0 nm by 7.8 percent
- [PASS] First rung: a whole pair of 1.742 nm is inside 2.0 nm by 12.9 percent
- [PASS] First rung: a mask writer at 1.19 nm at the mask puts two masks at 0.42 nm at the wafer
- [PASS] First rung: a fifth to spare under 2.0 nm means 1.6 nm
- [PASS] First rung: changing errors of 1.139 nm in place of 1.393 nm are 0.82 of them
- [PASS] First rung: a machine at the 90th percentile with 0.38 nm against a population figure of 0.24 nm is about one and a half times it
- [PASS] First rung: by the old formula 1.393 nm and a fixed term of 0.08 nm give 1.395 nm
- [PASS] First rung: a joint-case pair of 1.984 nm is inside 2.0 nm by 0.8 percent
- [PASS] First rung: 0.675 W into a 0.2 m channel at a Nusselt number of 4.36 drops 411 mK from glass to water
- [PASS] First rung: a drop of 160 mK is about three times a 57 mK trim
- [PASS] First rung: a drop of 489 mK is about nine times a 57 mK trim
- [PASS] First rung: 5.8 litres a minute through 16 channels of 5 mm is a Reynolds number of about 1,600 at 22 C
- [PASS] First rung: the same flow in a 10 mm header has about 760 Pa of dynamic pressure
- [PASS] First rung: 100 ppm of 400 N over 8 micrometres is 5,000 N/m
- [PASS] First rung: the 16.8 ppm left beside the motor's 83.2 is 840 N/m
- [PASS] First rung: six reflections each a hundredth weaker, and a larger share absorbed, raise the first mirror's heat 8.4 percent
- [PASS] First rung: eleven reflections each a hundredth weaker put about 12 percent more light on the first illuminator mirror
- [PASS] First rung: 40 micrometres on a beam patch of 47 mm radius is about a thousandth of it
- [PASS] First rung: a wavefront total of 0.2367 nm is inside a fifth of 0.30 nm by 0.0033 nm
- [PASS] First rung: 0.353 nm per kelvin times a 160 mK drop is 0.06 nm
- [PASS] First rung: failure rates of 4.4 to 5.6 percent are about one test in twenty
- [PASS] First rung: 1.295 nm is 7.5 percent inside a requirement of 1.4 nm
- [PASS] First rung: 1.343 nm is 4.1 percent inside a requirement of 1.4 nm
- [PASS] First rung: fifteen contradictions gone, two in the reviewed text and two ledger wordings make nineteen
- [PASS] First rung: 26 of 36 tests at a wall leave ten on ordinary instruments
- [PASS] First rung: 0.50 Pa m3/s is about three times 0.18
- [PASS] First rung: 34 of 89 numbers is fewer than two in five
- [PASS] First rung: 42 of 731 numbers is about one in seventeen
- [PASS] First rung: one reading good to 0.61 nm is 2.2 times finer than 1.36 nm
- [PASS] First rung: a dose mark of 0.4 percent is a fifth inside 0.5 percent
- [PASS] First rung: 1.844 nm is 7.8 percent inside 2.0 nm
- [PASS] First rung: 1.742 nm is 12.9 percent inside 2.0 nm
- [PASS] First rung: 18 picked values among 34 rows is more than half
- [PASS] First rung: 6 major, 7 moderate and 4 minor findings are 17
- [PASS] First rung: 0.35 and 0.2 percent in quadrature are 0.403 percent
- [PASS] First rung: 0.403 of 0.5 percent leaves 19.4 percent to spare
- [PASS] First rung: 0.873 percent times 0.90 is 0.786 percent
- [PASS] First rung: 0.786 percent times 66 percent is the share of 0.52 percent
- [PASS] Second rung: 13 nm lines at aperture 0.33 are a k1 of 0.318
- [PASS] Second rung: 13 nm lines at aperture 0.2965 are a k1 of 0.286
- [PASS] Second rung: 120 of 160 wafers an hour is three quarters
- [PASS] Second rung: 130 of 170 wafers an hour is 76 percent
- [PASS] Second rung: 140 nm of focus scaled by the square of the apertures 0.25 and 0.30 is 97 nm
- [PASS] Second rung: a 3 nm blur leaves 77 percent of the contrast of lines at 26 nm pitch
- [PASS] Second rung: a perfect thin mask gives a two-beam contrast of 0.906
- [PASS] Second rung: a perfect thin mask, 5 percent flare and a 3 nm blur give a steepness of at most 2.08
- [PASS] Second rung: mask contrast 0.774, 5 percent flare, 3 nm blur and 0.2 nm jitter give a steepness of 1.77
- [PASS] Second rung: a mask contrast of 0.959 is needed at a 3 nm blur and 5 percent flare
- [PASS] Second rung: a mask contrast of 0.828 is needed at a 2 nm blur and 5 percent flare
- [PASS] Second rung: a mask contrast of 0.816 is needed at a 2 nm blur and 3.5 percent flare
- [PASS] Second rung: a mask contrast of 0.775 is needed at a 1.5 nm blur and 3.5 percent flare
- [PASS] Second rung: 0.519 percent of the doorway's light reaches the wafer through all eight factors of the chain, each counted once
- [PASS] Second rung: the ceiling for a fifth to spare in the worst listed case is 2.523 W at the wafer
- [PASS] Second rung: a source of 550 W gives 2.555 W at the wafer at the end of the mirrors' life
- [PASS] Second rung: at 2.854 W fresh the scan runs at 0.366 m/s at 30 mJ/cm2
- [PASS] Second rung: the drive laser for a 550 W source is about 47.3 kW at the 2019 efficiency
- [PASS] Second rung: at a 500 W source the illuminator would have to pass 71.7 percent for a fifth
- [PASS] Second rung: a fifth under 1.1 nm leaves 0.88 nm, a share of 0.655 of the 1.343 nm Chapter 2's rows give across the scan
- [PASS] Second rung: one reading of 1.36 nm needs 24 readings averaged to reach the 0.282 nm allotted
- [PASS] Second rung: a ten-reading average at 0.282 nm needs one reading good to 0.891 nm, 1.53 times finer than 1.36 nm
- [PASS] Second rung: with a fixed difference of 0.096 nm across the scan the pair's machine part keeps a fifth at a share of 0.620
- [PASS] Second rung: Chapter 2's 140 nm of focus scaled to aperture 0.33 is 80 nm
- [PASS] Second rung: 1.0 nm with a fifth to spare leaves 0.80 nm, a share of 0.575 of the 1.391 nm the rows give at this machine
- [PASS] Second rung: a ten-reading average at 0.247 nm needs one reading good to 0.782 nm, 1.74 times finer than 1.36 nm
- [PASS] Second rung: one reading of 1.36 nm needs 31 readings averaged to reach 0.247 nm
- [PASS] Second rung: the mask-height row grows by the ratio of the tangents of 6 and 3.86 degrees, 1.558
- [PASS] Second rung: the binding scale row asks one reading of 0.644 nm in a ten-average, so 1.36 nm readings need 45 before a lot
- [PASS] Second rung: a worst need of 2.205 W with a fifth to spare at the end of mirror life asks a source of about 593 W
- [PASS] Second rung: 90 nm of focus against 80 nm needed keeps 11.1 percent, not a fifth
- [PASS] Second rung: a worst need of 2.253 W with a fifth to spare at the end of mirror life asks a source of about 606 W, so 610 W
- [PASS] Second rung: 610 W at the end of mirror life gives 2.834 W at the wafer, and the worst need of 2.253 W keeps 20.5 percent
- [PASS] Second rung: one reading of 1.36 nm against 0.596 nm needed is 2.28 times too coarse
- [PASS] Second rung: a three-dimensional diffusion length of 9.5 nm is about 5.5 nm along one axis
- [PASS] Third rung: Chapter 3's 80 nm of focus scaled by (0.33/0.55)^2 is about 29 nm
- [PASS] Third rung: 29 nm of focus with a fifth to spare asks 36.25 nm, so 37 nm on a 1 nm grid
- [PASS] Third rung: three quarters of the maker's 175 wafers an hour is about 131
- [PASS] Third rung: 0.7 nm overlay with a fifth to spare is 0.56 nm
- [PASS] Third rung: two more mirrors at 67% leave about 0.45 of the light
- [PASS] Third rung, version 0.1 (withdrawn as a requirement): a 4690 W source at the 2019 ratio of 21.5 kW of laser per 250 W asks about 403 kW of laser
- [PASS] Third rung, version 0.1 (withdrawn): a wafer table at 80 m/s2 puts an 8x mask table at 640 m/s2
- [PASS] Third rung: the reticle stage's reported 32g is about 39 m/s2 at the wafer through an 8x reduction
- [PASS] Third rung: 0.7 nm read as matched, times the NXE:3800E's 0.8 / 0.9, is about 0.62 nm on one table
- [PASS] Third rung: 0.622 nm with a fifth to spare is about 0.498 nm
- [PASS] Third rung: 3.51 W at the wafer from a 600 W source is a share of about 0.585%
- [PASS] Third rung: the same source on eight mirrors at 7% instead of 0.67^8 (4.06%) falls to about 58% of it
- [PASS] Third rung: 37 nm of focus over a 29 nm need keeps about 21.6% to spare
- [PASS] Third rung: a 26 mm step at 8g, speeding up and slowing down, takes about 36.4 ms
- [PASS] Third rung: the mask-height factor across the scan (4x) is twice the one along it (8x), 1.558
- [PASS] Third rung: 0.498 nm is about 29% tighter than the 0.7 nm reported
- [PASS] Third rung: a 0.30 nm wavefront budget with a fifth to spare is 0.24 nm
- [PASS] Third rung: 4.98 W at the wafer from a 600 W source is a share of about 0.83%
- [PASS] Sandbox: a three-quarter-power law means 2.5 times the corrections per halving of overlay

**TOTAL: 990 checks · 990 pass · 0 fail** — All checks pass — the survey is internally consistent.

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

One caution first, from the second referee pass. The figures in this subsection assume that the machine spends the same time not exposing at both doses, and that light alone sets its speed at both. This dossier's own throughput sum, made in its second chapter, uses different turnaround times at the two doses; fitting one model to both throughputs on that basis gave 0.24 to 0.28 metres a second, 1.2 to 1.45 watts and 0.50 to 0.58 percent. A third referee then showed that the correction overshot. Between fields the table must also step 26 millimetres sideways, which takes about 83 thousandths of a second whatever the dose, longer than the turnaround; with that included, the fit returns the figures of this subsection (0.3 metres a second, 1.6 watts, 0.64 percent). So the range the two throughputs support is 0.24 to 0.31 metres a second, 1.2 to 1.6 watts and 0.49 to 0.64 percent (claim `H4`), and everything that follows is a conjecture about scale within it.

The same two throughputs measure something section 03 could only estimate. Ten more mJ/cm² on 96 fields is 8.2 joules; if it takes 5.5 seconds to deliver, the wafer receives 1.5 watts while the light is on. That is 0.60 percent of that generation's 250 watts at the doorway. The pulse trains agree: five thousand pulses of 5 millijoules, at 0.60 percent, put 0.15 joules on a field, and 20 mJ/cm² needs 0.17. Counting mirrors gave 0.85 to 1.4 percent. So the count of section 03 is too generous by a factor of 1.4 to 2.3, and if the machine cannot scan as fast as its light allows at the lower dose, by more. Something between the doorway and the wafer loses light that a list of mirrors and membranes does not show.

That splits the factor of about three in claim `O3` in two. At 30 mJ/cm² the light is in use for 16.5 of every 26.7 seconds, about six tenths of the time; the rest is stepping, measuring and swapping wafers. Six tenths of 0.60 percent is the 0.37 percent that machine delivers averaged over time. Idle time accounts for a factor of 1.6. Unlisted losses account for the remaining factor of 1.4 to 2.3. One candidate is colour, and it turns out to be a small one. A source maker's patent gives the numbers: one mirror reflects a band 0.6 to 0.7 nm wide, and ten in a row pass a band of about 0.27 nm [US 7,394,083], which is the very band in which source power is quoted. Light at the edges of that band still gets through at only half strength, so counting each mirror at its best over-counts the light by a factor of about 1.2 to 1.3. An earlier version of this section assumed a narrower mirror band and put the factor at 1.6 to 1.7; that was wrong. A factor of 1.1 to 1.9 is still unexplained. A second candidate is roughness. By the usual rule for a rough mirror, which scatters a share of its light equal to the square of 4π times the roughness over the wavelength, fine roughness of 0.07 to 0.15 nm, the range two makers have published [Lowisch ’07] [Cummings ’13], would cost 0.4 to 2 percent a mirror and a factor of 1.05 to 1.24 over eleven, but only if the reflectivities counted here were measured on smoother test pieces. Whether they were is not established. Carried forward, the estimate makes a prediction. If the optics of an NXE:3800E pass the same 0.60 percent of 500 watts, it has 3.0 watts at the wafer, exposes for about 8 of its 16.4 seconds, and is expected to scan at about 0.4 metres a second at 30 mJ/cm², twice the 2019 machine's speed at that dose.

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

What it would take to build a machine that reaches the same result is a different question, and this dossier's second chapter takes it up on its own page: a requirements tree, a first design for 17 nm lines, and the reviews that design has so far failed. That chapter is still open.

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

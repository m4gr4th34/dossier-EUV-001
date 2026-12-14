# Which layers 0.33-NA EUV scanners print in volume production (7 / 5 / 3 nm logic, DRAM 1z-1c), at what pitches, with what illumination

Research run 2026-12-13. 22 tool calls. Most primary sources (SPIE Digital Library, IEDM/VLSI papers, TechInsights) could not be read: SPIE returned a bot-detection page and AnandTech now redirects to its forum. Nearly every figure below is a **trade-press or analyst figure (REPORTED)**, not a manufacturer's paper. Labels used here:
- [MFR] = manufacturer statement
- [ANALYST] = analyst or wiki estimate (SemiAnalysis, WikiChip, SemiWiki)
- [PRESS] = trade press relaying industry sources

## Q1. Which layers are printed by EUV at each node, and at what pitches? Tightest single-exposure metal pitch? Is anything printed at a true 13 nm half-pitch?

### Takeaway
In logic, EUV goes on the tightest back-end layers: the lowest metals (M0/M1/M2), the vias (V0/V1/V2) and the contacts. Cut layers also use it, by common analyst account, but no reachable source named them. The tightest metal is about 36 nm pitch at 7 nm-class, 28 nm at N5 (M0) and about 23 nm at N3E.
- **28 nm pitch (14 nm half-pitch)** is about the floor for single-exposure 0.33-NA EUV in production.
- **TSMC N3B** needed EUV double patterning on V1, V2, M0, M1 and M2.
- **TSMC N3E** went back to single exposure on relaxed pitches. The pitch tabulated for it (23 nm) would put single exposure below 28 nm. That figure conflicts with SALELE being listed for N3, so it is unresolved.

**No source found shows true 13 nm half-pitch (26 nm pitch) lines printed by single-exposure 0.33-NA EUV in volume production.** Where pitches below about 28 nm exist (N3-class, 23 nm reported for N3E), they are reported as multi-patterned (SALELE / LELE) in the tabulated sources.

### Cited Findings
**Samsung 7LPP (2018 VLSI; production 2018-19)**
- Fin pitch 27 nm, gate pitch 54 nm, M1 and Mx 36 nm.
- Single-exposure EUV on "two critical layers", not named in the article. Fins stay ArFi SAQP. More than 25% fewer masks than ArFi. [ANALYST relaying MFR talk] — [WikiChip Fuse, "VLSI 2018: Samsung's 2nd Gen 7nm, EUV Goes HVM"](https://fuse.wikichip.org/?p=1479)
- Samsung's production press release for 7LPP. [MFR; layer list not read] — [Samsung Newsroom](https://news.samsung.com/global/samsung-electronics-starts-production-of-euv-based-7nm-lpp-process)

**TSMC N5 (HVM 2020)**
- "It is believed that TSMC N5 process uses 11-13 EUV masks", replacing about 35 immersion layers.
- Mask count about 115 without EUV, about 81 with it (N7 about 87).
- MMP 28 nm; fin pitch 27 nm (generic 5 nm table). [ANALYST, hedged] — [WikiChip N5](https://en.wikichip.org/wiki/N5)
- N5 M0 minimum metal pitch 28 nm, M2 35 nm, fin pitch 28 nm, contacted gate pitch 51 nm. [ANALYST, SemiAnalysis, Dylan Patel & Afzal Ahmad, 2022-12-21] — [SemiAnalysis, "TSMC's 3nm conundrum"](https://newsletter.semianalysis.com/p/tsmcs-3nm-conundrum-does-it-even)

**TSMC N3B / N3E (2022-23)**
- N3B: about 25 EUV layers, almost double N5's count.
- N3B: multi-patterned EUV on V1, V2, M0, M1 and M2.
- N3E: 19 EUV layers; three layers that needed EUV double patterning moved to single EUV patterning on relaxed pitches.
- N3B contacted gate pitch 45 nm. [ANALYST] — [SemiAnalysis 2022-12-21](https://newsletter.semianalysis.com/p/tsmcs-3nm-conundrum-does-it-even)

**3 nm-class table** [ANALYST; WikiChip's table is internally inconsistent: an unlabeled row reads 30/23/23/28 nm]

| Process | Gate pitch | Interconnect pitch | Patterning listed |
|---|---|---|---|
| TSMC N3E | 48 nm | 23 nm | SALELE |
| Samsung 3GAE / SF3E | 40 nm | 32 nm | SALELE |
| Intel 3 | 50 nm | 30 nm | "SE EUV + DUV SAQP" |

Source: [WikiChip 3 nm](https://en.wikichip.org/wiki/3_nm)

**Intel 4 (HVM 2023, Meteor Lake)**
- EUV and SAQP both used at the tightest pitches; which layers is not stated.
- M2 and M4 at 45 nm. Intel 7's M1 was 36 nm, and Intel 4 relaxes or scales it by about 1.4x (wording unclear in the fetch).
- M0 contacts formed by single damascene. [ANALYST] — [WikiChip Fuse, "A Look At Intel 4"](https://fuse.wikichip.org/news/6720/a-look-at-intel-4-process-technology/3)
- Intel's own Intel 4 document exists but was not read. — [Intel 4 PDF](https://cdrdv2-public.intel.com/788849/Intel%204.pdf)

**imec, SPIE Advanced Lithography, Feb 2018**
- At N7, EUV was expected in HVM for back-end metal and via layers at 36-40 nm metal pitch.
- The next-node single-exposure targets were N5 metal-2 at 32 nm pitch and contact holes at 36 nm pitch.
- Stochastic failures (nanobridges, broken lines, missing contacts) limit single-exposure dimensions. — [phys.org / imec, 2018-02-26](https://phys.org/news/2018-02-imec-limits-euv-lithography-exposure.pdf)

**SPIE papers whose titles show the 28 nm pitch single-exposure frontier (2021); contents NOT read (bot wall):**
- "Metal layer single EUV expose at pitch 28 nm", Proc. SPIE 11609, doi:10.1117/12.2584733 — [link](https://spiedigitallibrary.org/conference-proceedings-of-spie/11609/2584733/Metal-layer-single-EUV-expose--at-pitch-28/10.1117/12.2584733.full)
- "EUV single patterning exploration for pitch 28 nm", Proc. SPIE 11614, doi:10.1117/12.2584730 — [link](https://ebooks.spiedigitallibrary.org/conference-proceedings-of-spie/11614/116140Q/EUV-single-patterning-exploration-for-pitch-28-nm/10.1117/12.2584730.full)
- "Extending 0.33 NA EUVL to 28 nm pitch using alternative…", Proc. SPIE 11609, doi:10.1117/12.2583800 — [link](https://ebooks.spiedigitallibrary.org/conference-proceedings-of-spie/11609/116090T/Extending-033-NA-EUVL-to-28-nm-pitch-using-alternative/10.1117/12.2583800.full)

### Inferences
- **The commonest volume EUV logic layers are tight lower metals (Mx lines/spaces) and vias/contacts (holes), in roughly equal measure.** Samsung 7LPP's two layers and the N3B list (V1, V2, M0, M1, M2: three metal, two via) both point this way.
- **For a 13 nm-class requirement:** a "13 nm" label at 0.33 NA corresponds in practice to about 28 nm pitch (14 nm half-pitch) lines, or about 32-36 nm pitch vias/contacts, as the single-exposure limit. True 26 nm pitch lines are multi-patterned or left to High-NA. This is an inference from the pitches above, not a stated fact.
- **Size of the 23 nm N3E figure vs single exposure:** at 0.33 NA and 13.5 nm, 23 nm pitch means k1 = 11.5 × 0.33 / 13.5 ≈ 0.28 (half-pitch). That is above the 0.25 two-beam limit, so single exposure is not impossible in principle, but it is extreme. The table lists SALELE for N3. Treat 23 nm as single exposure as unconfirmed.

### Gaps
- No primary layer-by-layer list (IEDM/VLSI paper or TechInsights) was readable for any node.
- Cut layers (gate cut, fin cut, metal cut): widely said by analysts to be EUV at N5/N3, but no reachable source states it.
- TSMC N7+ and N6 EUV layer counts: the TSMC/AnandTech pages now redirect; not confirmed. Widely repeated figures are "up to 4" (N7+) and "one more" (N6) — unconfirmed, do not cite.
- Samsung 5LPE and 3GAE EUV layer counts: not found.
- Intel 4 EUV layer count and named layers: not found in a reachable source.

## Q2. How many EUV layers per node?

### Takeaway
EUV layer counts per node (all estimates or reports):

| Node | EUV layers | Basis |
|---|---|---|
| Samsung 7LPP | 2 | [ANALYST relaying MFR] |
| TSMC N5 | about 11-13 | [ANALYST] |
| TSMC N3B | about 25 | [ANALYST] |
| TSMC N3E | 19 | [ANALYST] |
| Samsung DRAM 1a (14 nm) | 5 | [MFR] |
| SK hynix DRAM 1b | 4 | [PRESS] |
| SK hynix DRAM 1c | 5-6 | [PRESS] |

### Cited Findings
- **TSMC N5:** "believed" 11-13 EUV masks. — [WikiChip N5](https://en.wikichip.org/wiki/N5)
- **TSMC N3B / N3E:** about 25 / 19 EUV layers. — [SemiAnalysis 2022-12-21](https://newsletter.semianalysis.com/p/tsmcs-3nm-conundrum-does-it-even)
- **Samsung 7LPP:** two critical layers. — [WikiChip Fuse](https://fuse.wikichip.org/?p=1479)
- **Samsung D1a (14 nm) DRAM:** mass production of DDR5 announced Oct 2021. EUV on five layers, the only maker then doing so per the article. D1x was "EUV-enhanced" (2020), count not given. SK hynix 1a used EUV (LPDDR4, 2021). Micron then planned EUV for 2024 (NXE:3600). [MFR via PRESS] — [Tom's Hardware, 2021-10-12](https://www.tomshardware.com/news/samsung-mass-produces-ddr5-using-five-layer-euv-node); [Samsung Newsroom](https://news.samsung.com/us/samsung-14nm-euv-ddr5-dram-mass-production-most-advanced)
- **SK hynix:** 1b expanded to four EUV layers; 1c "five or more" (the headline says six). An SK hynix executive spoke at a Korean lithography conference about applying more than five EUV layers to 1c. Source chain: ZDNet Korea → TweakTown. The article also has a node-generation labelling inconsistency. [PRESS, 2025-08-11] — [TweakTown](https://www.tweaktown.com/news/106957/sk-hynix-ramps-1c-dram-to-6-euv-layers-preps-for-high-na-euv-designs-to-destroy-samsung-in-hbm/index.html)

### Inferences
- EUV layer count roughly doubled per logic node from N5 to N3B. N3E cut it by moving away from EUV double patterning.
- DRAM uses 1-6 EUV layers per node, far fewer than logic.

### Gaps
- Which DRAM layers are EUV: commonly said to be the bit-line contact / storage-node contact / landing-pad and periphery layers. **No source found names them.**
- Micron 1γ (1-gamma) EUV layer count and Samsung 1b/1c counts: not found.
- DRAM pitches: not found.

## Q3. What illumination is used for the tightest metal and for contact/via layers? Any published pupil shapes?

### Takeaway
No production pupil shape (N5/N3 metal or via) was found in any reachable source. Foundries do not publish their SMO pupils. Published material is generic:
- **Lines at 28-36 nm pitch:** dipole, typically leaf-shaped / SMO freeform.
- **Contacts:** quadrupole or quasar-like freeform.
- **Pupil fill:** the NXE:3400B can go to 20% pupil fill without light loss. Below 20% costs throughput.
- **Pupil rotation:** pupil rotation across the arc field (reported up to over 24°) pushes tight-pitch SMO pupils below 20% fill.

### Cited Findings
- **ASML NXE:3400B product page** [MFR]:
  - Off-axis illumination with "advanced freeform pupil shaping"; sigma range 0.06-1.0 (earlier 0.2-0.9).
  - Dedicated chuck overlay 1.4 nm; matched-machine overlay 2 nm.
  - ≥125 wph at 20 mJ/cm².
  - Supports volume production at 7 and 5 nm nodes; no layers named.
  — [ASML NXE:3400B](https://www.asml.com/products/euv-lithography-systems/twinscan-nxe3400b)
- **Fred Chen, SemiWiki, 2020-03-15** [ANALYST/commentary]:
  - A 20% pupil-fill lower limit without light loss is possible on the NXE:3400B.
  - Dense pitches of 40 nm or less need strongly off-axis illumination; a dipole is shown for 28 nm vertical lines.
  - SMO pupils can need 1-3% fill.
  - Ring-field pupil rotation (>24° reported; 18° example) forces fill below 20%, and on NXE:3400 that means lost throughput.
  — [SemiWiki, "The Need for Low Pupil Fill in EUV Lithography"](https://semiwiki.com/lithography/283820-the-need-for-low-pupil-fill-in-euv-lithography/)
- **imec 2018:** illumination for N5 M2 (32 nm pitch) and 36 nm contacts not stated; only "source mask optimization" mentioned. — [phys.org](https://phys.org/news/2018-02-imec-limits-euv-lithography-exposure.pdf)
- **Further sources not read** (titles only; bot wall or not fetched):
  - Erdmann (Fraunhofer IISB), SPIE AL 2024 presentation — [PDF](https://iisb.fraunhofer.de/content/dam/iisb2014/en/Documents/presentations/2024/SPIE-AL-2024-Erdmann.pdf)
  - "Progress on 0.33 NA EUV Systems for HVM", doi:10.1117/12.2532110
  - "EUV low-n attenuated phase-shift mask on random logic", Proc. SPIE 12051, doi:10.1117/12.2614000 — [link](https://astronomicaltelescopes.spiedigitallibrary.org/conference-proceedings-of-spie/12051/120510P/EUV-low-n-attenuated-phase-shift-mask-on-random-logic/10.1117/12.2614000.full)

### Inferences
- **For a requirement:** expect production lines/spaces at 28-36 nm pitch under a dipole or leaf dipole near the 20% fill limit. Expect contacts and vias under quadrupole / quasar freeform pupils. This is consistent with the dossier's own Chapter 2 choice (leaf dipole at 20% fill, four poles for contacts), but no foundry pupil confirms it.

### Gaps
- No published pupil (shape, sigma, fill) for any specific production layer at TSMC, Samsung or Intel.
- No numbers read from SPIE papers on N3/N5 via illumination (access blocked).
- Pupil fill of NXE:3600D / 3800E illuminators: not found here.

## Q4. Which layers does the industry discuss most as critical (stochastics, cost)?

### Takeaway
The most discussed critical layers are:
- **Vias/contacts:** stochastic missing or merged holes; local CD uniformity.
- **Tightest metal lines at 28-32 nm pitch:** bridges and breaks.

The cost debate centres on EUV double patterning of M0/M1/M2/V1/V2 at N3B, which N3E reduced.

### Cited Findings
- **imec 2018:** stochastic nanobridges, broken lines and missing contacts limit single-exposure EUV. Named targets: N5 M2 at 32 nm pitch and 36 nm-pitch contacts. Resists alone are insufficient; mask, stack, exposure and etch must be co-optimised. — [phys.org / imec](https://phys.org/news/2018-02-imec-limits-euv-lithography-exposure.pdf)
- **SemiAnalysis:** N3B's EUV double patterning of V1, V2, M0, M1 and M2 drove cost. N3E moved three such layers to single exposure. — [SemiAnalysis 2022-12-21](https://newsletter.semianalysis.com/p/tsmcs-3nm-conundrum-does-it-even)

### Inferences
- A "typical" critical 0.33-NA EUV layer splits into two kinds:
  - (a) a 28-36 nm-pitch metal line/space layer;
  - (b) a via/contact hole layer at about 32-40 nm pitch.
- Holes are the stochastically harder of the two and need more dose. This is consistent with makers rating throughput at 20-30 mJ/cm² while contact layers run hotter, but no reachable source gives per-layer doses.

### Gaps
- Per-layer production doses (mJ/cm²) for metal vs via: not found.
- Defect-rate figures per layer type from foundries: not found.

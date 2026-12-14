# Production EUV prints 14 nm, not 13

In volume production, a 0.33-NA EUV scanner of the NXE:3400C / 3600D / 3800E class does not print true 13 nm half-pitch lines. Its typical job is the tightest back-end layers of 5 nm and 3 nm logic: the lowest metals (M0, M1, M2) at about 28-36 nm pitch, and the vias and contacts under and over them at about 32-40 nm pitch. Single exposure stops at about **28 nm pitch (14 nm half-pitch)**. Anything finer at N3 is reported as EUV double patterning. The "13 nm" on the maker's data sheets is a resolution rating, last demonstrated on test wafers. Every number in this report is a maker, analyst or trade-press figure (REPORTED in the dossier's sense), and many are search excerpts. SPIE full texts, which hold most of the real process-window and overlay data, could not be read. The headline figures are:

| Quantity | Figure | Basis |
|---|---|---|
| Depth of focus for 13 nm lines | 150 nm | one 2016 prototype result |
| Depth of focus for 32 nm-pitch lines | 212 nm at 10% exposure latitude | imec data, 2022 |
| Scanner focus control | under 60 nm | 2016 slides |
| NXE:3600D overlay | 1.1 nm matched-machine, 1.7 nm on product | no one-chuck figure found |
| Resist blur | about 3-5 nm (sigma) | models and research resists |

None of the focus figures is a production process window.

That last row matters most for Chapter 3. Fixing the image bar at a blur of 1.0-1.5 nm asks for a resist two to five times sharper than anything reported. Yet resists with blur of about 3-5 nm have printed 13 nm half-pitch lines on 0.33-NA scanners. That suggests the dossier's image bar, not the physics, is what makes 13 nm look impossible.

## Lower metals and vias carry the EUV load, at 28 nm pitch and up

The EUV layer count has grown with each logic node. Samsung's 7LPP put single-exposure EUV on **two critical layers**, with metal at 36 nm pitch and gate pitch at 54 nm ([WikiChip Fuse](https://fuse.wikichip.org/?p=1479)). TSMC N5 is believed to use **11-13 EUV masks** replacing about 35 immersion layers ([WikiChip N5](https://en.wikichip.org/wiki/N5)). Its tightest metal, M0, is 28 nm pitch, with M2 at 35 nm and contacted gate pitch at 51 nm ([SemiAnalysis](https://newsletter.semianalysis.com/p/tsmcs-3nm-conundrum-does-it-even)).

N3 shows where single exposure ends. N3B needed about **25 EUV layers, with EUV double patterning on V1, V2, M0, M1 and M2**. N3E fell back to 19 EUV layers by moving three of those to single exposure on relaxed pitches ([SemiAnalysis](https://newsletter.semianalysis.com/p/tsmcs-3nm-conundrum-does-it-even)). WikiChip's table lists N3E interconnect at 23 nm pitch with SALELE (a double-patterning flow), Samsung SF3E at 32 nm and Intel 3 at 30 nm ([WikiChip 3 nm](https://en.wikichip.org/wiki/3_nm)). That table is internally inconsistent, so 23 nm in a single exposure is unconfirmed.

imec has said the same thing for years. In 2018 it named N5 metal-2 at 32 nm pitch and contacts at 36 nm pitch as the next single-exposure targets. It said stochastic bridges, breaks and missing contacts set the limit ([phys.org / imec](https://phys.org/news/2018-02-imec-limits-euv-lithography-exposure.pdf)). By 2021 it was printing 28 nm-pitch single-exposure lines on an NXE:3400 and called 24 nm pitch the tool's extreme ([TechXplore / imec](https://techxplore.com/news/2021-02-single-exposure-patterning-capability-033na-euvl.pdf)). imec places the 0.33-NA single-exposure limit at **pitch 32-28 nm** ([Vandenberghe, imec](https://conference-indico.kek.jp/event/125/contributions/2303/attachments/1712/1950/Presentation_Geert_VandenbergheIMEC.pdf)).

DRAM uses far fewer EUV layers:

| Maker and node | EUV layers | Source |
|---|---|---|
| Samsung 1a (14 nm) DDR5 | 5 | [Tom's Hardware](https://www.tomshardware.com/news/samsung-mass-produces-ddr5-using-five-layer-euv-node) |
| SK hynix 1b | 4 | [TweakTown, relaying ZDNet Korea](https://www.tweaktown.com/news/106957/sk-hynix-ramps-1c-dram-to-6-euv-layers-preps-for-high-na-euv-designs-to-destroy-samsung-in-hbm/index.html) |
| SK hynix 1c | five or more | same |

No source named which DRAM layers these are, or their pitches. Cut layers are widely said to be EUV at N5 and N3, but no reachable source confirmed it.

The typical critical layer therefore comes in two kinds:

- **Lines and spaces at 28-36 nm pitch**, where the failures are bridges and breaks.
- **Holes at 32-40 nm pitch**, which suffer more from stochastic failures and need more dose.

### Illumination: dipoles for lines, four-pole shapes for holes, near 20% pupil fill

No foundry has published a production pupil. The NXE:3400B offers freeform pupil shaping with sigma from 0.06 to 1.0 ([ASML NXE:3400B](https://www.asml.com/products/euv-lithography-systems/twinscan-nxe3400b)). Its illuminator can fill **20% of the pupil without losing light**. Pitches of 40 nm or less need strongly off-axis dipoles; source-mask-optimised pupils can want 1-3% fill. Pupil rotation across the ring field (over 24 degrees reported) pushes tight-pitch pupils below 20% at a cost in throughput ([SemiWiki, F. Chen](https://semiwiki.com/lithography/283820-the-need-for-low-pupil-fill-in-euv-lithography/)).

The generic practice is a dipole, often leaf-shaped, for lines, and quadrupole or quasar shapes for contacts. That matches Chapter 2's leaf dipole at 20% fill and four poles for contacts, but no production source confirms it.

## Measured focus range exceeds 150 nm at the pitches that matter

Only two numeric depth-of-focus (DOF) figures surfaced.

- **26 nm pitch (13 nm lines):** an NXE:3350B prototype with a custom Y-dipole printed 13 nm dense lines with **150 nm of DOF**, in both a chemically amplified and a non-chemically-amplified resist. The exposure latitude was not stated ([Smeets, ASML, EUVL Symposium 2016, slide 36](https://euvlsymposium.lbl.gov/pdf/2016/Oral/Mon_S3-1.pdf)).
- **32 nm pitch lines:** imec focus-exposure data give **212 nm of DOF at 10% exposure latitude** ([Mack et al., SPIE 2022](https://static1.squarespace.com/static/60106e4f45502509466c0e52/t/628232bf6d24572a467092ff/1652699840379/SPIE+2022+Probabilistic+Process+Window.pdf)).

The closest thing to a contact figure is imec's 21 nm pillars at 42 nm pitch: 115-154 nm of DOF at 10% latitude, at a dose of 102 mJ/cm² ([Pak et al., MNE 2021](https://imec-publications.be/server/api/core/bitstreams/a19f7046-8cc7-48e0-8d22-572bf7eb420b/content)). No published DOF was found for 28 nm-pitch production metal or for 40-48 nm-pitch vias.

These are best-case figures for a single pitch with an optimised pupil. A real metal layer overlaps several pitches and line ends, so its common window is smaller. The only through-pitch figures found are High-NA simulations, where the overlapping window is about 0.7-0.9 of the single-pitch one ([Hsu & Liu, 2017](https://www.frontiersin.org/articles/10.1515/aot-2017-0024/pdf)).

Against these windows sits the scanner's own **focus control: under 70 nm on the NXE:3350B and under 60 nm on the NXE:3400B** ([Smeets 2016](https://euvlsymposium.lbl.gov/pdf/2016/Oral/Mon_S3-1.pdf)). The statistic behind those figures is not stated, and no itemised 0.33-NA focus budget, no 3600D/3800E focus figure and no published "DOF must be k times the budget" rule was found. imec's High-NA work uses a 35 nm focus budget and accepts an image when its normalised image log-slope (NILS) exceeds 2 ([Thakare et al., imec](https://imec-publications.be/server/api/core/bitstreams/9ca29bff-eccc-47dd-b7d5-ce83e5916562/content)). That is the same "steepness of 2" criterion the dossier uses.

## Overlay: 1.1 nm matched and 1.7 nm on product for the 5 and 3 nm machine

The maker publishes two overlay figures per machine:

- **Dedicated-chuck overlay (DCO):** two layers printed on the same wafer table.
- **Matched-machine overlay (MMO):** two layers printed on different tables or machines.

| Machine | DCO (nm) | MMO (nm) | On-product claim | Source |
|---|---|---|---|---|
| NXE:3350B | 1.5 | 2.5 | (7 nm: 3.5 OPO, 2.5 for the scanner) | earlier dossier reading; [AnandTech](https://at-web1.www.anandtech.com/show/13143/asml-ships-twinscan-nxt2000i-scanner-7nm-5nm) |
| NXE:3400B | 1.4 | 2.0 | (5 nm: 2.4 OPO, 1.9 for the scanner) | [ASML](https://www.asml.com/en/en/products/euv-lithography-systems/twinscan-nxe3400b); [AnandTech](https://at-web1.www.anandtech.com/show/13143/asml-ships-twinscan-nxt2000i-scanner-7nm-5nm) |
| NXE:3400C | 1.4 | 1.5 | — | [ASML](https://www.asml.com/en/en/products/euv-lithography-systems/twinscan-nxe3400c) |
| NXE:3600D | **not found** | 1.1 (factory best 0.6-0.8 per axis) | "enabling 1.7 nm OPO", 160 wph at 30 mJ/cm² | [ASML EUVL 2022](https://euvlitho.com/2022/P3.pdf); [ASML EUVL 2023](https://euvlitho.com/2023/P62.pdf); [SemiWiki](https://semiwiki.com/semiconductor-services/techinsights/314387-asml-euv-update-at-spie/) |
| NXE:3800E | ≤0.8 (acceptance target) | ≤0.9 | "supporting 1.4 nm OPO (m+3σ)", ≥220 wph at 30 mJ/cm² | [ASML EUVL 2023](https://euvlitho.com/2023/P62.pdf) |

In every machine where both figures are published, the one-table figure is the tighter. The gap shrank from 1-2 nm on early tools to **0.1 nm on the 3400C and 3800E**. The maker measures these figures mark to mark, in resist, with its own alignment sensor and a special test reticle, not on device patterns ([Bits&Chips 01/2021, DUV test](https://issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779)).

On-product overlay (OPO) is the overlay measured on real chips, with every error source included. How much of it the scanner may take has stayed in a narrow band:

- 2.5 of 3.5 nm at 7 nm, and 1.9 of 2.4 nm at 5 nm ([AnandTech](https://at-web1.www.anandtech.com/show/13143/asml-ships-twinscan-nxt2000i-scanner-7nm-5nm)).
- In 2022, leading logic and memory makers were running **2-2.5 nm OPO**, and optical marks sit at pitches of several hundred nanometres against 20-30 nm device pitches ([Semiconductor Engineering](https://semiengineering.com/how-overlay-keeps-pace-with-euv-patterning)).
- Matched overlay over the on-product claim is about 0.65 for both the 3600D (1.1/1.7) and the 3800E (0.9/1.4).

Pairs that mix EUV and DUV are looser: the NXT:2000i is specified at 2.5 nm cross-matched OPO with EUV ([ASML NXT:2000i](https://www.asml.com/en/products/duv-lithography-systems/twinscan-nxt2000i)).

No source gives OPO for a named pair of layers (via over metal, contact over gate, a DRAM storage-node contact) at 5 nm, 3 nm or in DRAM.

## Production resists blur by 3-5 nm, and they still printed 13 nm lines

No calibrated blur was found for any named production resist. The figures that exist come from models and research resists:

| Resist | Blur | Basis |
|---|---|---|
| Metal-oxide | **3.35 nm sigma** | calibrated on 30 nm half-pitch contacts ([Maas et al., ASML, JM3 2018](https://spiedigitallibrary.org/journals/Journal-of-MicroNanolithography-MEMS-and-MOEMS/volume-17/issue-4/041003/Stochastics-in-extreme-ultraviolet-lithography--investigating-the-role-of/10.1117/1.JMM.17.4.041003.pdf)) |
| Chemically amplified | 4 nm acid blur, undefined (projected 3 nm acid plus 2 nm electron) | assumed ([Naulleau et al., 2014](https://escholarship.org/content/qt3c845996/qt3c845996.pdf?t=n4yb59)) |
| Chemically amplified | 5 nm sigma | illustrative commentary ([SemiWiki, Chen](https://semiwiki.com/lithography/360717-edge-roughness-differences-among-euv-resists)) |

"Blur" is not one quantity across these sources. It can be a Gaussian sigma, an undefined acid-diffusion length, or a fitted point-spread width. The 2008-era figures of 15-17 nm used a different metric and cannot be compared ([Anderson et al., 2008](https://escholarship.org/content/qt4cp7h9zt/qt4cp7h9zt.pdf?t=q8653n)).

Resolution has nonetheless reached 13 nm. Inpria's metal-oxide resist printed **13 nm half-pitch lines at 35 mJ/cm² on an NXE:3300** in 2015 ([Kocsis et al., EUVL Symposium 2015](https://euvlsymposium.lbl.gov/pdf/2015/Oral_Tuesday/Session8_EUV%20Resist%203/S8.1_Kocsis.pdf)). The 3350B prototype produced its 150 nm window at the same half-pitch a year later.

Research doses sit at or above the maker's 30 mJ/cm² rating:

- About 45 mJ/cm² for 32 nm-pitch metal and 33 mJ/cm² for 36 nm-pitch contacts in chemically amplified resist ([imec 2018](https://www.imec-int.com/en/imec-magazine/imec-magazine-march-2018/imec-pushes-the-limits-of-euv-lithography-single-exposure-for-future-logic-and-memory-applications)).
- 45 mJ/cm² combined for 28 nm-pitch contacts printed in metal oxide with two line exposures ([EEJournal / imec](https://www.eejournal.com/industry_news/imec-pushes-single-exposure-patterning-capability-of-0-33na-euvl-to-its-extreme-limits/)).

Foundry production doses were not found. imec reported in 2026 that chemically amplified resist at 0.33 NA could not reach 22-24 nm pitch in a single print ([EEJournal / imec](https://www.eejournal.com/industry_news/imec-demonstrates-the-extension-of-chemically-amplified-resists-for-high-na-euv-lithography/)).

## What the evidence implies for the four choices (INFERENCE, not sourced figures)

Everything in this section is the report writer's inference from the figures above. Under Chapter 3's rule, the requirement (Y3) was fixed before any calculation and may not be moved by the drafter after a result. These points therefore inform the author's rulings and a possible fresh requirement; they do not license the drafter to change Y3.

**Line width.** 13 nm is the machine's resolution rating and has been shown on test wafers, so it is a defensible name for the machine. The production layer the machine exists for is 14 nm half-pitch (28 nm pitch) lines plus vias at 32-40 nm pitch. A study that wants to be "typical" would carry both:

- 13 nm lines as the resolution demonstration;
- 14 nm lines with 32-36 nm-pitch contacts as the production pair.

This is close to what image13 already reports: 14 nm lines pass at a blur of 2 nm or less.

**Image focus range.** Measured single-pitch windows are 150-212 nm, overlapping windows are likely 0.7-0.9 of those, and scanner focus control is under 60 nm. A bar of **80-100 nm with every allowance on** sits between the two and is consistent with the evidence. 80 nm is the like-for-like rescaling of 100 nm at NA 0.30 (100 × (0.30/0.33)² ≈ 83 nm), which is what the first Chapter 3 referee asked for. 100 nm leaves about 40 nm over the NXE:3400B's focus control. No source picks between them.

**Resist blur.** Reported values put production-like blur at **about 3-5 nm sigma**. Keep 3 nm as the realistic assumption; a requirement of 1.0-1.5 nm is a work package beyond anything published.

The sharper finding is a tension. With 3 nm blur, the dossier's model says 13 nm lines fail the steepness bar of 2.0. Yet 13 nm lines were printed on 0.33-NA tools with real resists and a 150 nm window. Three explanations are possible:

- the bar of steepness 2.0 with every allowance stacked is stricter than what fabs accept for a printed window;
- the model's mask contrast is pessimistic;
- the 150 nm window used a looser line-width tolerance than the dossier's bar.

Resolving which one is a reading task (the Smeets slide's latitude and line-width criterion) and should come before anyone concludes that 13 nm needs an unpublished resist.

**Overlay.** For the 5 and 3 nm machine (3600D), the published matched figure is **1.1 nm**. Every published one-table figure is tighter than its matched one by at least 0.1 nm, so about **1.0 nm one-table** is the reading consistent with the maker's pattern; it is still an inference, since no 3600D one-table figure was found. The 3800E's ≤0.8 nm is for a machine sold for 2 nm.

For the pair of unlike layers, 1.7 nm is the only on-product figure attached to the 3600D. It is a capability claim with no layer pair named, and it holds process and mask errors the machine does not cause. Scoring the machine's part against 1.0-1.1 nm and the whole pair against 1.7 nm mirrors how the maker splits it (matched over on-product ≈ 0.65). This leaves Y3's 1.1 nm as the loose edge, as the referee said.

## Conclusion

The evidence moves the question. "Can a 0.33-NA machine print 13 nm lines?" has a published yes: 13 nm lines with a 150 nm window in 2016, and in a metal-oxide resist in 2015. What fabs actually ask of the tool is a 28 nm-pitch metal layer and a 32-40 nm-pitch via layer, about 1.1 nm matched overlay inside a 1.7 nm on-product budget, and a focus window of more than about 100 nm over a scanner contributing under 60 nm. So if Chapter 3's model says 13 nm needs a 1 nm resist blur, the first suspect is the model's bar or mask, not the resist. A design study anchored on 14 nm production lines and 13 nm as a rating would match how the real machine is used. The numbers that would settle all four choices (production process windows, one-table overlay for the 3600D, calibrated blur of named resists, named-pair on-product overlay) sit in SPIE papers that could not be read.

## Reading debt (blocked or unread)

**SPIE Digital Library (bot check on every fetch; not even abstracts read):**

- Single-exposure frontier:
  - "Metal layer single EUV expose at pitch 28 nm", Proc. SPIE 11609 (doi:10.1117/12.2584733)
  - "EUV single patterning exploration for pitch 28 nm", Proc. SPIE 11614 116140Q (doi:10.1117/12.2584730)
  - "Extending 0.33 NA EUVL to 28 nm pitch using alternative mask and controlled aberrations", Proc. SPIE 11609 116090T (doi:10.1117/12.2583800)
  - "28nm pitch single exposure patterning readiness by metal oxide resist", Proc. SPIE 11609 116090Q (doi:10.1117/12.2584713)
- Process windows and focus:
  - Leray et al., "NA0.33 EUV extension for HVM: testing single patterning limits", Proc. SPIE 13424 1342403 (2025, doi:10.1117/12.3052244)
  - "Improving EUV sub-40nm via single patterning using wavefront and …", Proc. SPIE 12953 1295306 (doi:10.1117/12.3009878)
  - "Depth of focus in high-NA EUV lithography", Proc. SPIE 12494 124940O (doi:10.1117/12.2658394)
  - "Best focus alignment through pitch strategies for hyper-NA EUV", Proc. SPIE 12953 129530O (doi:10.1117/12.3010846)
- Dose and resist blur:
  - "EUV dose reduction for pitch 28nm line space", Proc. SPIE 13215 132150K (doi:10.1117/12.3034646)
  - "Measurement and modeling of diffusion characteristics in EUV resist", Proc. SPIE 10809 108090B (doi:10.1117/12.2502226)
- Overlay:
  - "On-product overlay solutions for DUV and EUV mix scanner", Proc. SPIE 12051
  - PC12750 PC1275003
  - PC12953 PC129530N
  - "Cross-platform NXE-NXT machine-to-machine overlay matching", Proc. SPIE 10587 1058709 (doi:10.1117/12.2297387)
- Illumination and masks:
  - "Progress on 0.33 NA EUV Systems for HVM" (doi:10.1117/12.2532110)
  - "EUV low-n attenuated phase-shift mask on random logic", Proc. SPIE 12051 (doi:10.1117/12.2614000)

**Other blocked or unread sources:**

- IRDS 2022/2023 lithography overlay tables (download blocked; the stored copy lost the table).
- ASML EUVL Workshop 2023 roadmap slides, euvlitho.com/2023/P1.pdf (permission request unanswered, not retried).
- The NXE:3600D and 3800E product pages (numbers lost in stored copies); no one-table overlay figure and no focus-control figure found for either.
- Intel's own Intel 4 document (not read).
- TSMC N7+/N6 layer pages (now redirect).
- Fraunhofer IISB SPIE 2024 slides on illumination (not read).
- Lam dry-resist 28 nm-pitch data.
- IBM's dry-resist paper (returned 404).
- Chris Mack's lithoguru articles (not reached).

**Specific facts not found in any source read:**

- A production pupil for any named layer.
- Production doses per layer.
- On-product overlay for a named layer pair.
- Which DRAM layers are EUV, and their pitches.
- The exposure latitude and line-width tolerance behind the 150 nm window of 2016.
- Calibrated blur for any named production resist.

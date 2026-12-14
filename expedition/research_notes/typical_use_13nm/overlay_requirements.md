# Overlay requirements and achieved overlay for 0.33-NA EUV: 7, 5, 3 nm logic and DRAM

Read 2026-12-13 by an automated reader. Every figure here is REPORTED (the maker's or the trade press's). Where a source was only a search excerpt or stored copy, it says so. SPIE Digital Library pages, IRDS PDFs and most of euvlitho.com could not be fetched: they returned a bot check, a host refusal, or an unanswered permission request. This note also draws on earlier dossier reading (ledger rows U1-U3, U6-U8, U17, Y1 and the research notes `useful_target_and_source_2026-12-10.md`, `allowances_read_2026-12-11.md`, `requirement_13nm_2026-12-12.md`, `products_specs_roadmap.md` in `expedition/research_notes/`), marked "[on file]".

## (a) The scanner's own overlay specs: dedicated chuck (DCO) and matched machine (MMO), per machine

### Takeaway
On every machine where the maker states both figures, DCO is the tighter one: 3400B 1.4 vs 2.0 nm, 3400C 1.4 vs 1.5 nm, 3800E <= 0.8 vs <= 0.9 nm (acceptance targets). No DCO figure was found for the NXE:3600D; its MMO is 1.1 nm. The maker measures DCO mark to mark, in resist, with its own alignment sensor, on a special reticle. It does not measure it on device patterns.

### Cited Findings
- **NXE:3400B** (spec, ASML product page): "a dedicated chuck overlay of 1.4 nm and a matched-machine overlay of 2 nm", measured "over the whole field and over the whole wafer". The page says the machine "supports EUV volume production at the 7 and 5 nm nodes" — [ASML NXE:3400B](https://www.asml.com/en/en/products/euv-lithography-systems/twinscan-nxe3400b) [on file, U6; read as search excerpt 2026-12-10]
- **NXE:3400B** (ASML slides, 2018): DCO < 1.4 nm, MMO < 2.0 nm, focus control < 60 nm — Fomenkov, EUV Source Workshop 2018, euvlitho.com/2018/S1.pdf [on file, allowances_read_2026-12-11.md]
- **NXE:3400C** (spec, ASML product page): DCO 1.4 nm, MMO 1.5 nm; >= 170 wph at 20 mJ/cm2 — [ASML NXE:3400C](https://www.asml.com/en/en/products/euv-lithography-systems/twinscan-nxe3400c) [on file, U2/Y1]
- **NXE:3400C** (roadmap value, 2018): MMO 1.7 nm at 155 wph. The later product page says 1.5 nm — ASML, EUVL Workshop 2018, euvlitho.com/2018/P3.pdf [on file, U7, search excerpt]
- **NXE:3600D** (spec and factory data, ASML slides, EUVL Workshop 2022, J. van Schoot): roadmap table "1.1 nm | 160wph", status released. The factory-acceptance chart is titled "NXE:3600D Matched Machine Overlay improvement confirmed in ASML factory acceptance testing" and shows "spec. 1.1nm" and "X 0.8nm Y 0.8nm … Best result to date". It also shows NXE:3400C "spec. 1.5nm" with a labelled value "1.6"; the reader's text was jumbled, so it is unclear which bar is which. No DCO on the page — [ASML, EUVL Workshop 2022, P3](https://euvlitho.com/2022/P3.pdf) (automated read of the PDF)
- **NXE:3600D** (ASML slides, EUVL Workshop 2023, R. Maas, "EUV Industrialization"): MMO "spec. 1.1nm"; measured "X 0.8nm Y 0.8nm" and "X 0.7nm Y 0.6nm", labelled "Best result to date" (individual systems; which bar is site and which is factory is unclear from the text). No DCO on the page — [ASML, EUVL Workshop 2023, P62](https://euvlitho.com/2023/P62.pdf) (automated read)
- **NXE:3600D** (press relaying SPIE 2022): "Matched machine overlay for the NXE:3400C was 1.5nm and is 1.1nm for the NXE:3600D"; 160 wph at 30 mJ/cm2. No DCO given — [S. Jones, SemiWiki/TechInsights, June 2022](https://semiwiki.com/semiconductor-services/techinsights/314387-asml-euv-update-at-spie/), reporting C. Smeets et al., Proc. SPIE PC12051, PC1205103 (2022), doi:10.1117/12.2614220
- **NXE:3600D** product page (stored copy): no numeric overlay figure survived the reader. The page says in-situ measurements and per-wafer correction of optics and stages optimise overlay for each wafer — [ASML NXE:3600D](https://asml.com/en/products/euv-lithography-systems/twinscan-nxe-3600d)
- **NXE:3800E** (acceptance-test targets, ASML slides 2023): the slide is titled "NXE:3800E ≥220 wph (30 mJcm-2) supporting 1.4 nm OPO (m+3σ)" and lists **"DCO ≤ 0.8 nm"** and **"MMO ≤ 0.9nm"** as ATP (acceptance test) targets. Another slide gives "0.9 nm Matched Machine Overlay", footnoted as an ASML acceptance test. Roadmap: NXE:4000F "<0.8 nm | 250 wph"; EXE:5000 1.1 nm; EXE:5200B <0.8 nm — [ASML, EUVL Workshop 2023, P62](https://euvlitho.com/2023/P62.pdf)
- **NXE:3800E** (press, first delivery March 2024): matched-machine overlay "below 1.1 nm", > 195 wph at 30 mJ/cm2 with an upgrade to 220 — [Tom's Hardware, Mar 2024](https://www.tomshardware.com/uk/tech-industry/manufacturing/asml-delivers-3rd-generation-euv-chipmaking-tool-for-2nm-and-beyond); [AnandTech](https://www.anandtech.com/show/21297/asml-delivers-first-2nm-generation-low-na-euv-tool-twinscan-3800e). The 2022 roadmap slide also listed the 3800E as "<1.1 nm | >195wph / 220wph" while it was in development — [ASML EUVL 2022 P3](https://euvlitho.com/2022/P3.pdf)
- **NXE:3800E** (ASML 2024 annual report): 0.9 nm vs 1.1 nm matched-machine overlay (3800E vs 3600D) — [ASML AR 2024, SEC](https://www.sec.gov/Archives/edgar/data/937966/000093796625000011/a2024annualreportbasedon.htm) [on file, products_specs_roadmap.md]
- **NXE:3800E** product page (stored copy, fetched 2026-12-13): no overlay number survived the reader. It describes in-situ measurement and per-wafer correction of optics and stages, plus improved stage alignment — [ASML NXE:3800E](https://www.asml.com/products/euv-lithography-systems/twinscan-nxe-3800e)
- **Older pairs for scale** [on file]: NXE:3300B 3.0 / 5.0 nm; NXE:3350B 1.5 / 2.5 nm (DCO / MMO) (Fomenkov 2016, euvlitho.com/2016/P2.pdf; U1). XT:1950 3.5 / 7 nm (US 9,134,625 background; U17)
- **How DCO is measured** [on file, U17]: a trade article on the NXT:2050i (DUV) describes a special reticle with 7 x 7 marks per field and two layers read by the machine's alignment sensor, typically 12 wafers in 3 lots. Champion wafers reached 0.7-0.8 nm maximum against a 1 nm spec — [Bits&Chips 01/2021](https://issuu.com/bitschips/docs/bits_chips_01_2021_web/s/12296779). The EUV test's mask, dose and statistic were not found.
- Roadmap press [on file]: NXE:3600D <= 1.1, NXE:3800E <= 0.9, NXE:3800F <= 0.9, NXE:4200G <= 0.8, NXE:4200H <= 0.7 nm MMO (Tom's Hardware, May 2026, relaying ASML). No DCO in these tables.

### Inferences
- The DCO-MMO gap where both are published: 0.6 nm (3400B: 1.4 vs 2.0, 30% tighter), 0.1 nm (3400C: 1.4 vs 1.5, 7% tighter), 0.1 nm (3800E targets: 0.8 vs 0.9, 11% tighter); 3350B 1.0 nm (1.5 vs 2.5); 3300B 2 nm. As matching improved, the gap shrank to about 0.1 nm.
- For the NXE:3600D, a DCO below its 1.1 nm MMO is expected by every precedent. Interpolating the 3400C (1.4) and 3800E (0.8) DCOs, and taking the ~0.1 nm gap of the two newest machines, gives roughly 1.0 nm. This is the drafter's inference, not a published figure.
- The referee's point holds: a one-table figure is at least as tight as the matched one. So if the design study's like-on-like / one-table requirement is pinned to the machine sold for 5 and 3 nm (the 3600D), 1.1 nm (its MMO) is the loose edge, and about 1.0 nm is the reading consistent with the published DCO/MMO pattern. The only published DCO in that class is the 3800E's <= 0.8 nm, and that machine is sold for 2 nm.
- Note: the 3600D's "1.1 nm" is a spec and its factory best is 0.6-0.8 nm per axis. Specs sit well above best results.

### Gaps
- No DCO figure found for the NXE:3600D in any source read: product page (numbers unreadable), SemiWiki, 2022 and 2023 workshop slides.
- The ASML EUVL Workshop 2023 roadmap slide (euvlitho.com/2023/P1.pdf) could not be read: the permission request went unanswered and was not retried.
- No statement found of the mark type, mask, dose or statistic (mean + 3 sigma? max?) of the EUV DCO and MMO tests. The 3800E OPO is stated as "m+3σ", the others are not.

## (b) On-product overlay (OPO) requirements and achieved OPO for critical pairs at 7, 5, 3 nm, and DRAM

### Takeaway
The figures are trade-level and per node, not per named layer pair. At 7 nm the requirement was OPO 3.5 nm with a 2.5 nm scanner share. At 5 nm the requirement was OPO 2.4 nm with a 1.9 nm scanner share. In 2022 leading logic and memory customers were running 2-2.5 nm OPO. The maker states that the NXE:3600D enables 1.7 nm OPO and that the NXE:3800E "supports 1.4 nm OPO (m+3σ)". No source read gave OPO for a named pair (via-to-metal, contact-to-gate, DRAM storage-node contact) at 5 or 3 nm.

### Cited Findings
- 7 nm: "on-product overlay requirement of 3.5 nm, so scanners have to support an overlay budget of 2.5 nm", achievable on the NXE:3350B and NXT:1980D. 5 nm: ASML working toward an OPO requirement of **2.4 nm**, so an overlay budget of **1.9 nm**, achieved by the NXE:3400B and NXT:2000i (A. Shilov, AnandTech, 2 Aug 2018, relaying ASML) — [AnandTech](https://at-web1.www.anandtech.com/show/13143/asml-ships-twinscan-nxt2000i-scanner-7nm-5nm)
- "A lot of logic companies are starting to look at risk production at 3.5nm on-product overlay" and the target is 2 nm OPO (M. Wylie, KLA-Tencor; M. LaPedus, 16 Nov 2017) — [Semiconductor Engineering, "Overlay Challenges On The Rise"](https://semiengineering.com/overlay-challenges-on-the-rise)
- "Leading memory and logic customers are running 2 to 2.5nm on-product overlay" (J. Mulkens, ASML fellow). With CD errors added, "you may end up with 4 to 5nm overlay and placement error in total". The article says OPO tolerances are "in the single-digit nanometer range for the 3nm generation" (22 nm metal pitch), and that at 5 nm overlay tolerance is typically 30% of feature size. Optical targets have a pitch of several hundred nm, against device pitches of about 20-30 nm. Chris Mack (Fractilia) says stochastics are expected to account for 50% of EPE at 3 nm (L. Peters, 9 Aug 2022) — [Semiconductor Engineering, "How Overlay Keeps Pace With EUV Patterning"](https://semiengineering.com/how-overlay-keeps-pace-with-euv-patterning)
- NXE:3600D: "Enabling 1.7nm On Product Overlay at increased productivity of 160 WPH (30 mJ/cm2)", a capability claim not labelled spec or measured — [ASML EUVL 2022 P3](https://euvlitho.com/2022/P3.pdf); [ASML EUVL 2023 P62](https://euvlitho.com/2023/P62.pdf)
- NXE:3800E: "supporting 1.4 nm OPO (m+3σ)" — [ASML EUVL 2023 P62](https://euvlitho.com/2023/P62.pdf)
- IRDS roadmap [on file, U3; search excerpt of the IRDS 2022 LER white paper, Table 1]: overlay on product (mean + 3 sigma) is about a fifth of the finest metal half-pitch: 3.0 nm at 15 nm, 2.4 nm at 12 nm, 2.0 nm at 10 nm. An older ITRS memory table shown by Samsung (2011) uses the same ratio (7.1 nm at 36 nm down to 4.5 nm at 23 nm).
- IRDS 2022 Lithography chapter (stored copy): the overlay rows of Table LITH-1 did not survive the reader. The text says "Overlay as low as 2nm mix and match has been demonstrated for full fields" (in the nanoimprint context) and that for DRAM "requirements on defectivity and overlay are not as stringent as in logic devices" (again in the nanoimprint context) — [IRDS 2022 Litho](https://Irds.Ieee.Org/images/files/pdf/2022/2022IRDS_Litho.pdf)
- Layers that use EUV [on file, U4/U12/Y2]: Samsung 7 nm used single EUV exposures for contact and metal (36 nm metal pitch, 54 nm gate pitch). TSMC N5 uses more than ten EUV single-exposure layers (28-30 nm metal pitch, 48-51 nm gate pitch). N3's contacted gate pitch is 45 nm.

### Inferences
- If the scanner's share is about 2.5/3.5 to 1.9/2.4 (see (c)), then 1.7 nm OPO (3600D) implies a machine share of about 1.2-1.35 nm, and 1.4 nm OPO (3800E) about 1.0-1.1 nm. That is consistent with the stated MMOs of 1.1 and 0.9 nm. This is arithmetic on press ratios, not a source.
- By the IRDS fifth-of-half-pitch rule, a 13 nm half-pitch needs about 2.6 nm OPO, and the 14-15 nm lines actually printed on N5 need 2.8-3.0 nm. The maker's 1.7 nm OPO (3600D) is tighter than that rule, consistent with EPE budgets also having to absorb CD and stochastic errors.

### Gaps
- No OPO for named layer pairs (via-to-metal, contact-to-gate, metal-to-via, DRAM storage-node contact) at N5 or N3 was found. SPIE papers that likely hold such data (e.g. "On-product overlay solutions for DUV and EUV mix scanner", Proc. SPIE 12051-48; PC12750 PC1275003; PC12953 PC129530N, a sub-3 nm GAA paper) were blocked by bot checks.
- DRAM: no EUV DRAM overlay requirement or achieved figure was found. Searches returned SPIE profile pages only. The 3600D and 3800E are marketed for "leading-edge DRAM nodes", with no DRAM-specific overlay figure.
- The IRDS 2022/2023 overlay table values could not be read directly: irds.ieee.org is blocked for downloads and the stored copy is missing the table.

## (c) The share of on-product overlay the scanner is allowed

### Takeaway
The only explicit split found: 7 nm, 2.5 of 3.5 nm (71%); 5 nm, 1.9 of 2.4 nm (79%), as linear ratios in a 2018 press relay of ASML. No split for 3 nm or for DRAM was found.

### Cited Findings
- 7 nm 3.5 nm OPO and 2.5 nm scanner budget; 5 nm 2.4 nm OPO and 1.9 nm scanner budget — [AnandTech, 2 Aug 2018](https://at-web1.www.anandtech.com/show/13143/asml-ships-twinscan-nxt2000i-scanner-7nm-5nm)
- [on file, ledger M5] The dossier's own reading gives a machine share of 41% or 64% of OPO, depending on whether contributions add linearly or in quadrature (OPEN-UNVERIFIED).
- 3800E: "≥220 wph … supporting 1.4 nm OPO (m+3σ)" with DCO <= 0.8 and MMO <= 0.9 nm — [ASML EUVL 2023 P62](https://euvlitho.com/2023/P62.pdf). MMO/OPO = 0.64 here, and 0.65 for the 3600D (1.1/1.7).

### Inferences
- If the press splits are quadrature budgets, the non-scanner remainder is sqrt(3.5^2-2.5^2) = 2.45 nm at 7 nm and sqrt(2.4^2-1.9^2) = 1.47 nm at 5 nm. As linear shares, the scanner holds 71-79%. The maker's MMO/OPO ratio for the 3600D and 3800E is about 0.65 in both. These are arithmetic on reported figures; the convention behind them is not stated.

### Gaps
- No primary (SPIE, ASML) source with an explicit OPO budget breakdown (scanner vs metrology vs process vs mask) for an EUV layer pair was read.

## (d) Is one-chuck/one-machine overlay quoted tighter than matched for the same machine, and by how much? How are EUV-DUV pairs handled?

### Takeaway
Yes, in every case found. The gap fell from 1-2 nm on early tools to about 0.1 nm on the 3400C and 3800E. Layer pairs that mix EUV and DUV use "cross-matching" (mix-and-match) overlay. The NXT:2000i is specified at 2.5 nm cross-matching OPO with EUV, looser than either platform's own MMO.

### Cited Findings
| Machine | DCO | MMO | Gap | Status |
|---|---|---|---|---|
| NXE:3300B | 3.0 | 5.0 | 2.0 | spec [on file, U1] |
| NXE:3350B | 1.5 | 2.5 | 1.0 | spec [on file, U1] |
| NXE:3400B | 1.4 | 2.0 | 0.6 | spec ([ASML page](https://www.asml.com/en/en/products/euv-lithography-systems/twinscan-nxe3400b)) |
| NXE:3400C | 1.4 | 1.5 | 0.1 | spec ([ASML page](https://www.asml.com/en/en/products/euv-lithography-systems/twinscan-nxe3400c)) |
| NXE:3600D | not found | 1.1 | — | spec ([SemiWiki 2022](https://semiwiki.com/semiconductor-services/techinsights/314387-asml-euv-update-at-spie/); [EUVL 2023 P62](https://euvlitho.com/2023/P62.pdf)) |
| NXE:3800E | ≤0.8 | ≤0.9 | 0.1 | ATP target ([EUVL 2023 P62](https://euvlitho.com/2023/P62.pdf)); MMO 0.9 also in [AR 2024](https://www.sec.gov/Archives/edgar/data/937966/000093796625000011/a2024annualreportbasedon.htm) |

- EUV-DUV: "The NXT:2000i can achieve a 2.5 nm cross-matching on-product overlay", and wafer table improvements "enhance the system's matching to EUV" — [ASML NXT:2000i page](https://www.asml.com/en/products/duv-lithography-systems/twinscan-nxt2000i) (stored copy 2026-12-13). AnandTech: "on-product overlay of 2.5 nm in mix-and-match use with EUV" for 7 and 5 nm logic — [AnandTech 2018](https://at-web1.www.anandtech.com/show/13143/asml-ships-twinscan-nxt2000i-scanner-7nm-5nm)
- Older cross-platform figures [on file, allowances_read_2026-12-11.md]: NXE:3300B matched to immersion about 3.5 nm (Peeters et al., Proc. SPIE 9048, 2014, abstract); NXE:3350B era below 2.5 nm "regularly achieved" (Pirati et al., abstract).
- In typical device stacks, critical layers are EUV and non-critical layers ArF; a device may have 50 or more mask levels — [Semiconductor Engineering 2022](https://semiengineering.com/how-overlay-keeps-pace-with-euv-patterning)
- A paper on NXE-NXT machine-to-machine matching exists (Proc. SPIE 10587, 1058709, 2018, doi:10.1117/12.2297387, "Cross-platform NXE-NXT machine-to-machine overlay matching supporting…"). Its text was blocked, and only the title was seen in search results.

### Inferences
- For the design study, the referee's point is supported by every published pair: a one-table figure must be at or below the matched one. For the 5/3 nm-class machine (3600D, MMO 1.1 nm), a one-table requirement of 1.1 nm is the loosest defensible reading. Applying the 0.1 nm gap of the 3400C and 3800E gives about 1.0 nm, and the next machine's published DCO is <= 0.8 nm. Choosing about 1.0 nm for like-on-like on one table, with 1.1 nm for other-table/matched, mirrors the maker's pattern. The 1.0 nm is still an inference, since no 3600D DCO was found.
- Cross-matched EUV-DUV pairs are specified looser (2.5 nm OPO), so critical pairs on a 13 nm machine are presumably EUV-on-EUV.

### Gaps
- No NXE:3600D DCO; no DCO/MMO test definition for EUV (mask, dose, statistic); no SPIE full text on NXE-NXT matching numbers; no DRAM-specific figures.

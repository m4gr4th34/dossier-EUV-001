# What the maker publishes for its 13 nm machines, and what chips of that generation print (read 2026-12-12)

Provenance, not the paper. Read by an AI system with automated search and page readers on 12 December 2026 for Chapter 3
(chain 11, run 1). Every vendor figure is REPORTED: a specification or a slide, not a measurement this dossier can check.
Ledger rows Y1 and Y2 hold what is used.

## The machines

| Machine | Stated use | Resolution, aperture | Throughput and the dose it is stated at | Overlay | Where read |
|---|---|---|---|---|---|
| TWINSCAN NXE:3400C | "EUV volume production at the 7 and 5 nm nodes" | 13 nm; NA 0.33; illuminator sigma 0.06-1 | >= 170 wafers/hour at 20 mJ/cm2; >= 135 at 30 mJ/cm2 | 1.4 nm on one wafer table ('dedicated chuck'), 1.5 nm matched (already in ledger U6) | ASML product page, asml.com/en/products/euv-lithography-systems/twinscan-nxe3400c (search excerpt of the page text, 2026-12-12) |
| TWINSCAN NXE:3600D | "EUV volume production at the 5 and 3 nm Logic nodes and leading-edge DRAM nodes" | 13 nm; NA 0.33 | >= 160 wafers/hour at 30 mJ/cm2; "15% to 20% productivity improvement" over the NXE:3400C at 30 mJ/cm2 | matched-machine overlay 1.1 nm; "enabling 1.7 nm on product overlay at ... 160 WPH (30 mJ/cm2)"; at customers 160 wph at 30 and 180 wph at 20 mJ/cm2 | ASML product page (stored copy read 2026-12-12: the page's number fields did not survive the automated reader; the numbers 13 nm, 0.33, >= 160 are from a third-party copy of the same page, environmental-expert.com); S. Jones, "ASML EUV update at SPIE", SemiWiki / TechInsights, 24 June 2022, reporting C. Smeets et al., "0.33 NA EUV systems for high-volume manufacturing", Proc. SPIE PC12051, PC1205103 (2022), doi:10.1117/12.2614220 (search excerpt); ASML slides at the EUVL Workshop, June 2022 (P3) and June 2023 (P1, P62), search excerpts only |
| TWINSCAN NXE:3800E | "high-volume manufacturing of 2 nm Logic nodes and leading-edge DRAM nodes" | 0.33 | > 195 wafers/hour at 30 mJ/cm2, 220 with an upgrade | matched: "less than 1.1 nm" (Tom's Hardware, March 2024) against 0.9 nm on ASML's 2023 roadmap slide - A CONFLICT, kept visible | ASML product page (stored copy; number fields unreadable); A. Shilov, Tom's Hardware / AnandTech, 13 March 2024; ASML roadmap slide, EUVL Workshop 2023 (P1), search excerpt |

Not found: an overlay figure on one wafer table for the NXE:3600D or NXE:3800E; what dose, mask or pattern the overlay figures
are measured with; any statement of the image steepness or contrast at which 13 nm lines are printed (one search; S. D. Hsu et
al., Adv. Opt. Technol. 6, 293 (2017), doi:10.1515/aot-2017-0024, says only that the 0.33 scanner "is able to support 13-nm
half-pitch resolution"; A. Erdmann et al., Adv. Opt. Technol. 6, 187 (2017), doi:10.1515/aot-2017-0019, review how the mask's
height costs contrast - neither was read beyond its excerpt).

Could not be read: the ASML slides of the 2022 EUVL Workshop (euvlitho.com, P3) as a whole - the fetch asked for a permission
nobody answered and was not retried; only the search engine's excerpt is used. The SPIE presentations are abstracts only.

## The chips

- TSMC N5 (in production 2020): "more than ten" EUV layers, each a single exposure replacing several immersion exposures (TSMC
  at IEDM 2019, as reported by P. McLellan, Cadence Breakfast Bytes, 13 January 2020, and D. James, Semiconductor Digest); up to
  14 EUV layers (Tom's Hardware). Minimum metal pitch 28 nm in WikiChip's table for N5; 30 nm in WikiChip Fuse's own estimate
  ("TSMC Details 5 nm") and in the roadmap figure Wikipedia quotes; gate pitch 48 nm (WikiChip Fuse estimate) to 51 nm (tables).
- TSMC N3: contacted gate pitch 45 nm, disclosed by TSMC (WikiChip Fuse, "TSMC N3, and Challenges Ahead"); tightest metal pitch
  about 24 nm in the roadmap figure Wikipedia quotes; a forum post (SemiWiki) says N3 needs EUV double patterning for its
  tightest layers - weak, recorded as a lead only.

The drafter's reading (not a source's): the tightest SINGLE exposures on chips of the 5 nm generation are at a pitch of 28 to
30 nm, that is lines of 14 to 15 nm; 13 nm (26 nm pitch) is the machine's stated resolution, not a pitch found on a chip read
about here. The contacts of such a chip sit at the gate pitch, 45 to 51 nm.

## What was decided from this (ledger Y3, Y4; the drafter's, under the author's standing delegation; fixed before any
calculation of the chapter and not to be changed after a result is seen)

- Lines: 13 nm, the maker's stated resolution and the author's name for the chapter.
- Overlay: 1.1 nm, the maker's matched-machine figure for the machine it sells for 5 and 3 nm logic. Used for two layers printed
  alike on one machine and one wafer table too, because no one-table figure was found for that machine and a one-table figure
  cannot be looser than the matched one. Beside it, for comparison only: 1.4 / 1.5 nm (NXE:3400C).
- The pair of unlike layers (lines over contacts), scored two ways, neither counted as settled: the machine's part against
  1.1 nm; the whole pair against the 1.7 nm 'on product' the maker's slide gives for that machine.
- Throughput: 120 wafers an hour at 30 mJ/cm2 - three quarters of the >= 160 the maker rates that machine at, the fraction
  the author accepted for the 17 nm machine (130 of 170).
- The image: steepness of at least 2.0 at every field height over 100 nm of focus with every allowance on (5% flare, 3 nm of
  resist blur, 0.2 nm of jitter, 0.21 nm of random lens error) - Chapter 2's bar, its 140 nm of focus scaled by the square of
  the apertures.
- A fifth to spare on every budget.

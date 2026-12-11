# What "useful" overlay is for a 17 nm machine, and whether a 360 W source is reasonable

Research note, 2026-12-10 evening. Made at the author's request ("do research and make an informed decision
on what 'useful' is for overlay, i am not a fabrication expert ... what source for 360W? if that laser seems
reasonable, then make the claim and move forward"). Read by automated search; excerpts only, no person opened
the pages. Every figure below is REPORTED (a maker's page or slide, or press relaying the maker). Provenance,
not the paper.

## Overlay: what was found

| Source | What it says | Kind |
|---|---|---|
| ASML product page, TWINSCAN NXE:3400B (asml.com/en/products/euv-lithography-systems/twinscan-nxe3400b) | 'supports EUV volume production at the 7 and 5 nm nodes'; 'a dedicated chuck overlay of 1.4 nm and a matched-machine overlay of 2 nm', measured over the whole field and the whole wafer; >= 125 wafers/hour at 20 mJ/cm2, 96 shots | maker's specification |
| ASML product page, TWINSCAN NXE:3400C (asml.com/en/products/euv-lithography-systems/twinscan-nxe3400c) | dedicated chuck overlay 1.4 nm, matched-machine overlay 1.5 nm; >= 170 wph at 20 mJ/cm2, >= 135 at 30 | maker's specification |
| ASML, 2018 EUVL Workshop, slide 'Product: matched overlay, throughput' (euvlitho.com/2018/P3.pdf) | NXE:3350B 2.5 nm, 125 wph; NXE:3400B 2.0 nm, 125 wph; NXE:3400C 1.7 nm, 155 wph; source power 'from 10 W to > 250 W', drive laser 'from 20 to 40 kW' | maker's slide |
| AnandTech, 2 Aug 2018, 'ASML Ships Twinscan NXT:2000i' (anandtech.com/show/13143) | for a 7 nm node an on-product overlay requirement of 3.5 nm, so scanners have to support an overlay budget of 2.5 nm; achievable on the NXE:3350B and NXT:1980D | press relaying the maker |
| Semiconductor Engineering, 'Overlay challenges on the rise' | logic companies looking at risk production at 3.5 nm on-product overlay at 10/7 nm | press |
| SPIE abstracts (ASML authors, 2019-2020; doi:10.1117/12.2532110 and the authors' profile pages) | 'In 2019 we have seen the first 7 nm logic devices, manufactured on ASML NXE:3400 scanners'; NXE:3400 brought EUV to high-volume manufacturing of the 7 nm logic node | maker's abstracts |
| Semiconductor Engineering, 'How overlay keeps pace with EUV patterning' | leading customers running 2 to 2.5 nm on-product overlay at the 5 nm generation | press quoting the maker |

Already on file (ledger U1-U4): NXE:3350B under 1.5 nm on one machine, under 2.5 nm matched; roadmap rule of a
fifth of the half pitch (3.4 nm at 17 nm).

## Overlay: the decision (the drafter's, under the author's delegation; he may overrule it)

**A useful 17 nm machine places a layer within 1.4 nm of the layer below when both are exposed on the same
machine and the same wafer table, and within 2.0 nm when the table or the machine differs.**

Reasons, in order of weight:
1. These are the maker's figures for the NXE:3400B, the machine on which chips with these line widths (the
   '7 nm' generation, 36 nm pitch metal) went into volume production in 2019. A machine that meets them does
   what the machine that did the job was required to do.
2. They sit inside what the chips need: about 3.5 nm on the finished wafer, of which the machine may use 2.5 nm.
3. They are NOT the loosest pair on file. The NXE:3350B's 1.5 / 2.5 nm (proposed earlier as U5) was a
   development-era machine; the ninth referee called it the loosest available. 1.4 / 2.0 is tighter.
4. The pair used until now as 'strict' (1.046 / 1.18 nm) was scaled from the maker's newest machine, built for
   chips two to three generations finer (0.8 / 0.9 nm at 13 nm lines). It is more than a 17 nm layer needs. It
   stays on the page as a comparison, 'the newest machine's standard', and stops being the requirement.

What the decision does NOT do: it does not make the design pass. As refereed, the changing errors keep 19.9%
under 1.4 nm (not a fifth), and the pair of layers with its calibration counted as an offset (1.424-1.426 nm)
is outside 1.4 nm.

What it changes in the argument: the maker's own one-machine figure is a 'dedicated chuck' figure, that is,
both layers on the same wafer table. So 'same table' is the accepted scope of a one-machine overlay figure, not
a dodge - provided the design states it as a rule. The ninth referee's 'other table' case is what the maker
calls matched overlay, and its target is 2.0 nm, against which the other-table changing errors (1.18 nm) have
room; the pair of layers with its calibration is a separate question. Scan direction is not covered by this
and still needs a rule or a budget.

## Source power: what was found

| Source | What it says | Kind |
|---|---|---|
| ASML, 2018 EUVL Workshop slide (euvlitho.com/2018/P3.pdf) | source power from 10 W to > 250 W; drive laser from 20 to 40 kW | maker's slide |
| SPIE Advanced Lithography 2024, paper 12953-43 / Proc. SPIE 12953 129530V, Hummler et al. (abstract) | the NXE:3800E's +60 wph was 'made possible by an increase in EUV source power (to >500W)': droplet generator, higher-power CO2 drive laser, collector, plasma controls | maker's abstract |
| SPIE abstract quoted on SemiWiki (ASML authors) | 'Since introduction of the 250W EUV light source in 2018 ... the EUV source power delivered to lithography customers has doubled'; next generation > 600 W | maker's abstract |
| Bits&Chips, 24 Feb 2026 | ASML's current highest-power industrial source is 600 W; 1,000 W validated as a proof of concept | press |
| heise, TechSpot, TrendForce, Feb 2026 (relaying Reuters) | 600 W in recent production models at about 220 wph; 1,000 W demonstrated; lasers 'up to 40 kilowatts' | press |

## Source power: the decision

**360 W at the source's exit is a reasonable thing to ask, and the blueprint asks for it.** It lies between the
250 W class delivered to chip makers since 2018 and the > 500 W class delivered with the NXE:3800E; 600 W is in
industrial use. It is a specification on a bought-in subsystem, not a design, and REPORTED precedent, not a
measurement of this dossier's. With 360 W the light budget has a margin of a fifth and a reserve of a fifth
(the wafer is still limited to 1.56 W, so the mirrors, tables and wafer see nothing new).

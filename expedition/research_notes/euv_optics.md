# Carl Zeiss SMT reflective optics (illuminator + projection optics box) in ASML EUV scanners, 0.33 NA (NXE:3400/3600/3800) and 0.55 NA (EXE:5000/5200) — state as of December 2026

Research-method caveats that apply to the whole file (read first):
- The SPIE Digital Library (Proc. SPIE and JM3) returned a bot-wall on every attempt, so the primary Zeiss/ASML journal papers (van Schoot et al. JM3 2017; Lok/van Schoot et al. JM3 2025; Patra et al. JM3 2026; Kürz et al. Proc. SPIE 12953) were NOT read in full text. What is reported from them comes from (a) Zeiss/ASML slide decks hosted on euvlitho.com, euvlsymposium.lbl.gov and zeiss.com, (b) abstracts mirrored elsewhere, (c) trade-press coverage. Each bullet says which.
- Slide decks were read through a PDF-to-text extraction; where a table's row/column mapping was ambiguous this is flagged "mapping uncertain".
- "Spec" = published target/requirement; "achieved" = reported measurement; "analogy" = public-relations scaling; "my calculation" = arithmetic by this researcher (placed under Inferences only).
- Tool-generation key: Starlith 3100 = NXE:3100 (NA 0.25); Starlith 3300/3350 = NXE:3300B/3350B (NA 0.33); Starlith 3400 = NXE:3400B/C; Starlith 3600 = NXE:3600D; Starlith 3800 = NXE:3800E; Starlith 5000 = EXE:5000 (NA 0.55); EXE:5200B is the HVM successor.

Full source identities used repeatedly (short tags used below):
- [Z-SPIE21] P. Gräupner, P. Kürz (ZEISS), J. Stoeldraijer, J. van Schoot (ASML), "High NA EUV optics: preparing lithography for the next big step", SPIE Photomask Technology + EUV Lithography, slides dated 2021-09-27. https://asset-downloads.zeiss.com/catalogs/download/smt/2f5250f6-00a1-4d8e-a468-6bf812335b10/high-na-euv-optics_preparing-lithography-for-the-next-big-step.pdf
- [Z-EUVL21] L. Wischmeier, P. Graeupner, P. Kuerz (ZEISS), J. Stoeldraijer, J. van Schoot (ASML), "High NA EUV optics: a big step in lithographic resolution", EUVL Workshop, slides dated 2021-06-10. https://euvlitho.com/2021/P52.pdf
- [Z-EUVL24] M. Kaumanns, J. T. Neumann, O. Conradi, P. Graeupner (ZEISS), "Status and outlook of EUV optics at ZEISS", EUVL Workshop, 2024-06-06. https://euvlitho.com/2024/P22.pdf
- [Z-EUVL19] S. Migura (Carl Zeiss SMT; slides carry W. Kaiser VLSI-TSA footer), "Optics for EUV Lithography", EUVL Workshop, Berkeley, 2019-06-12. https://www.euvlitho.com/2019/P24.pdf
- [Z-EUVL18] S. Migura, "Optics for EUV Lithography", EUVL Workshop, Berkeley, 2018-06-13. https://www.euvlitho.com/2018/P22.pdf
- [Z-EUVL17] J. Liddle, J. Zimmermann, J. T. Neumann, M. Roesch, R. Gehrke, B. Kneer (ZEISS), E. van Setten, J. van Schoot, M. van de Kerkhof (ASML), "Latest developments in EUV optics", EUVL Workshop, 2017-06-15. https://www.euvlitho.com/2017/P23.pdf
- [Heil15] T. Heil, B. Kneer, S. Migura, J. Ruoff, M. Rösch, J. T. Neumann, W. Kaiser (ZEISS), J. van Schoot (ASML), "Anamorphic High NA Optics enabling EUV Lithography with sub 8nm Resolution", 2015 International Symposium on EUVL, Maastricht, 2015-10-07. https://euvlsymposium.lbl.gov/pdf/2015/Oral_Wednesday/Session9_EUV%20Lithography%20Extendibility/S9.2_Heil.pdf
- [Lowisch12] M. Lowisch, P. Kürz, O. Conradi, W. Kaiser, W. Seitz, G. Wittich (ZEISS), "Optics for the NXE:3300", 2012 International Symposium on EUVL, 2012-10-03. https://euvlsymposium.lbl.gov/pdf/2012/pres/M.%20Lowisch.pdf
- [Conradi11] O. Conradi, P. Kuerz, ... W. Kaiser (ZEISS, 19 authors), "Optics for EUV Production (NXE 3100 / NXE 3300)", 2011 International Symposium on EUVL (deck undated; charts run to Dec 2011). https://euvlsymposium.lbl.gov/pdf/2011/pres/Olaf%20Conradi.pdf
- [Bilski19] B. Bilski, J. Zimmermann, M. Roesch, J. Liddle (ZEISS), E. van Setten, G. Bottiglieri, J. van Schoot (ASML), "High-NA EUV imaging: challenges and outlook", Proc. SPIE 11177 (EMLC 2019), 2019-08-29. https://asset-downloads.zeiss.com/catalogs/download/smt/f07917ce-b35c-4980-a91d-595e6550eeb9/high-na-euv-imaging-challenges-and-outlook.pdf
- [HsuLiu17] S. D. Hsu, J. Liu (Brion/ASML), "Challenges of anamorphic high-NA lithography and mask making", Adv. Opt. Technol. 6(3-4), 293-310 (2017), DOI 10.1515/aot-2017-0024. https://frontiersin.org/journals/advanced-optical-technologies/articles/10.1515/aot-2017-0024/full
- [Bajt01] S. Bajt, J. Alameda, T. Barbee, M. Clift, J. A. Folta, B. Kauffman, E. Spiller (LLNL), "Improved reflectance and stability of Mo/Si multilayers", UCRL-JC-145925, 2001-10-22 (conference version of Opt. Eng. 41, 1797 (2002)). https://digital.library.unt.edu/ark:/67531/metadc733828/m2/1/high_res_d/802924.pdf
- [vKampen16] M. van Kampen (ASML Research), "EUV optics lifetime: Radiation damage, contamination, and oxidation", PXRNMS Workshop, Univ. Twente, 2016-11-10. https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf
- [Lin23] N. Lin, Y. Chen, X. Wei, W. Yang, Y. Leng, "Spectral purity systems applied for laser-produced plasma extreme ultraviolet lithography sources: a review", High Power Laser Sci. Eng. 11, e64 (2023), DOI 10.1017/hpl.2023.53. https://www.cambridge.org/core/product/591A22A0E15985426686F8ED0FD013D8/core-reader
- [ZeissHNA] ZEISS SMT web page "High-NA-EUV lithography" (retrieved 2026-12-08). https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/high-na-euv-lithography.html
- [ZeissEUV] ZEISS SMT web page "EUV lithography" (retrieved 2026-12-08). https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/euv-lithography.html
- [ZeissMag24] P. Kürz, ZEISS SMT Magazine, "High-NA-EUV lithography", 2024-01-25. https://www.zeiss.com/semiconductor-manufacturing-technology/smt-magazine/high-na-euv-lithography.html
- [ZeissPR24] ZEISS SMT press release on High-NA-EUV, 2024-01-30 (updated 2025-01-21). https://www.zeiss.com/semiconductor-manufacturing-technology/news-and-events/smt-press-releases/2024/high-na-euv-lithography.html

---

## 1. Mo/Si multilayer Bragg mirrors (period, bilayer count, reflectivity, bandwidth, caps, barriers, deposition, thickness control, thermal stability)

### Takeaway
The reflective coating is a ~6.9-7.0 nm-period Mo/Si quarter-wave-like stack (Mo fraction ~0.4, 40-60 periods) with measured peak R of 68-70% and ~0.5 nm FWHM (~3.7-4%) at 13.4-13.5 nm; sub-nm B4C barriers buy ~1-2% absolute R and thermal robustness, and a ~2 nm Ru cap costs ~1% R but gives oxidation resistance. Zeiss's published production requirements (2019) are R > 67%, layer-thickness control < 0.2%, lateral uniformity < 0.2%, stress ~100 MPa, thermal stability 200 °C.

### Cited Findings
- LLNL DC-magnetron-sputtered reference stack: period 6.9 nm, Γ (Mo fraction) = 0.42, 40 bilayers for capping studies; 50 bilayers for interface-engineered stacks; 60 bilayers for optimized standard stacks. Deposition in Ar at 1 mTorr. — [Bajt01](https://digital.library.unt.edu/ark:/67531/metadc733828/m2/1/high_res_d/802924.pdf)
- Measured peak reflectivities (achieved, lab witness samples, 2001): standard Mo/Si 68.2-68.8% at 13.4 nm, FWHM 0.533 nm; interface-engineered (B4C barriers) 70.0% at 13.5 nm with FWHM 0.545 nm, and 71.0% at 12.7 nm with FWHM 0.49 nm. — [Bajt01](https://digital.library.unt.edu/ark:/67531/metadc733828/m2/1/high_res_d/802924.pdf)
- Barrier recipe in that work: 0.4 nm B4C on the Mo-on-Si interface and 0.25 nm B4C on the Si-on-Mo interface. Period contraction from silicide formation fell from 0.52 nm per bilayer (no barrier) to about 0.36 nm with B4C on the Mo-on-Si interface. — [Bajt01](https://digital.library.unt.edu/ark:/67531/metadc733828/m2/1/high_res_d/802924.pdf)
- Capping trade-off (40-bilayer stacks, same report): 4.2 nm Si cap 66.6% at 13.4 nm; 2.3 nm Ru on Si 65.5%; 2.3 nm Ru directly on 1.3 nm Mo 62.0%; Ru(2.3 nm)/B4C(2.0 nm)/Si(2.0 nm) 65.9%. — [Bajt01](https://digital.library.unt.edu/ark:/67531/metadc733828/m2/1/high_res_d/802924.pdf)
- LLNL/EUV LLC patent US 6,780,496 ("Optimized capping layers for EUV multilayers") describes Ru as the most oxidation-resistant cap material tested, used on B4C or Mo diffusion barriers. — [OSTI record 921905](https://www.osti.gov/servlets/purl/921905)
- Fraunhofer IOF (Yulin, Naujok, Müller, Kaiser; PXRNMS 2016 poster): Mo/Si R = 69.9% with FWHM 0.50 nm at 13.5 nm (10° AOI, s-pol, measured at PTB). Thermal-stability ladder (Tmax, Rmax): plain Mo/Si < 100 °C (69%); Mo2C/Si ≤ 350 °C (67%); Mo/C/Si/C ≤ 400 °C (60%); Mo/Si3N4/Si/Si3N4 ≤ 600 °C (60%); MoSi2/Si ≤ 600 °C (42%). — [Yulin et al., IOF poster](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/poster-presentations/yulin-pxrnms-2016-development-of-xuv-multilayer-coatings-in-iof.pdf)
- Zeiss production coating requirements for scanner mirrors (spec slide, 2019): reflectivity > 67% with high bandwidth; layer thickness control < 0.2%; lateral uniformity < 0.2%; coating stress 100 MPa; thermal stability 200 °C. — [Z-EUVL19](https://www.euvlitho.com/2019/P24.pdf)
- Zeiss achieved coating values (NXE:3100/3300 era, 2011): wavelength matching Δλ = 0.2% (target ≤ 0.2%); reflectivity homogeneity ΔRmax 0.28% (target ≤ 0.4%). — [Conradi11](https://euvlsymposium.lbl.gov/pdf/2011/pres/Olaf%20Conradi.pdf)
- Simulation-standard mask/mirror stack used by Fraunhofer IISB/ASML in 2026: 40 bilayers of 3.0 nm Mo + 4.0 nm Si (7.0 nm period) with 2.0 nm Ru cap. — [Erdmann et al., SPIE AL 2026 slides](https://www.iisb.fraunhofer.de/content/dam/iisb2014/en/Documents/presentations/2026/SPIE-AL-2026-Erdmann.pdf)
- Zeiss public pages describe the coating as "more than 100 layers" (i.e. >50 bilayers), each a few nm thick, reflecting up to 70%. — [ZeissEUV](https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/euv-lithography.html); [ZeissPR24](https://www.zeiss.com/semiconductor-manufacturing-technology/news-and-events/smt-press-releases/2024/high-na-euv-lithography.html)
- ASML Research (2016) quotes 74% at 13.5 nm on a slide about a 60-period Mo/Si stack (label ambiguous in extraction; likely the theoretical value) and notes the stack is transparent to out-of-band light. — [vKampen16](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf)
- Secondary: the theoretical limit for 50 Mo/Si bilayers is about 75% at 13.5 nm; mask stacks use 40-50 bilayers with Ru cap. — [Wikipedia, "Extreme ultraviolet lithography"](https://en.wikipedia.org/wiki/Extreme_ultraviolet_lithography) (aggregator; not primary)
- Canonical review to cite for mechanisms (barrier layers, stress compensation, bandwidth broadening, caps, coating of large curved optics): E. Louis, A. E. Yakshin, T. Tsarfati, F. Bijkerk, Prog. Surf. Sci. 86(11-12), 255-294 (2011), DOI 10.1016/j.progsurf.2011.08.001. Only the abstract was accessible; it gives no numbers. — [DIFFER record](https://www.differ.nl/bibcite/reference/7444)

### Inferences
- My calculation: 0.2% thickness control on a 6.9-7.0 nm period is ~14 pm per bilayer — this is the origin of the "picometre-level" coating-control statement; the Bragg peak shifts by the same fraction (0.2% of 13.5 nm = 27 pm), consistent with the ≤0.2% wavelength-matching target against a ~0.5 nm (3.7%) FWHM passband.
- My calculation: FWHM 0.50-0.545 nm at 13.5 nm is Δλ/λ ≈ 3.7-4.0% for a single mirror; after ~11-12 reflections the system passband narrows to roughly the 2% "in-band" definition used for source power ([Lin23](https://www.cambridge.org/core/product/591A22A0E15985426686F8ED0FD013D8/core-reader) states 13.5 nm with 2% bandwidth).
- The gap between Zeiss's 200 °C stability requirement and IOF's <100 °C rating for barrier-free Mo/Si implies production scanner coatings must use interdiffusion barriers (B4C/C-type), though Zeiss does not publish its recipe.
- "Graded" coatings: because the Bragg condition is 2d·cosθ ≈ λ (refraction-corrected), each mirror needs a laterally varying period matched to its local angle of incidence; the <0.2% lateral-uniformity spec is the tolerance on that prescribed profile.

### Gaps
- Zeiss's actual production recipe (barrier material/thickness, Γ, exact bilayer count per mirror, cap composition) is not published; all recipe numbers above are from LLNL/IOF research stacks.
- No primary source found in this session for Zeiss's deposition method on projection mirrors (magnetron sputtering vs e-beam with ion polishing); LLNL and IOF use magnetron sputtering.
- Louis et al. 2011 and Bakshi (ed.), "EUV Lithography", 2nd ed. (SPIE Press 2018) were not accessible; textbook values were not checked against them. CXRO database was not queried.
- Angular bandpass of a 7 nm Mo/Si stack (in degrees) was not found as a number in any accessed source.

---

## 2. Mirror substrates, figure/MSFR/HSFR, polishing and metrology (incl. the "size of Germany" analogy)

### Takeaway
Zeiss has driven per-mirror figure error from ~350 pm rms (MET) to < 50 pm (3400 generation) and targets ~20 pm rms figure on the ~1 m-class High-NA mirrors, with measured mid-spatial roughness of 42-61 pm rms on High-NA mirrors; interferometric repeatability/reproducibility is ~10/20 pm rms. The "Germany" analogy exists in at least four inconsistent versions (Zeiss: 100 µm; Zeiss 2021 High-NA: ~20 µm; Zeiss "France": 15 µm; ASML: 1 mm) and must be quoted with its source.

### Cited Findings
- Per-mirror surface error by generation (Zeiss, 2012), figure / MSFR in pm rms: MET 350 / 250; ADT 250 / 200; NXE:3100 140 / 130; NXE:3300 90 / 100. HSFR not given. — [Lowisch12](https://euvlsymposium.lbl.gov/pdf/2012/pres/M.%20Lowisch.pdf)
- 2011 achieved values: residual figure error 0.1 nm rms; MSFR 59 pm on the NXE:3100 champion mirror and 102 pm on the first NXE:3300 mirror (other mirrors 52-78 pm). — [Conradi11](https://euvlsymposium.lbl.gov/pdf/2011/pres/Olaf%20Conradi.pdf)
- 2019 table for the 3300/3400 generation lists < 50, < 80, < 100 pm rms against figure, MSFR, HSFR (mapping uncertain in the extracted text; earlier-generation rows show 350/250/140 and 250/200/130-type sequences consistent with Lowisch 2012). — [Z-EUVL19](https://www.euvlitho.com/2019/P24.pdf)
- 2018: polished surface ~50 pm rms; interferometer repeatability ~10 pm rms, reproducibility ~20 pm rms. — [Z-EUVL18](https://www.euvlitho.com/2018/P22.pdf)
- Starlith 3400 slides (2019): mirror tilts controlled to sub-nrad accuracy; 50 pm surface deviation is equated to 100 µm on the scale of Germany. — [Z-EUVL19](https://www.euvlitho.com/2019/P24.pdf)
- High-NA mirror targets (2021): figure RMS ~20 pm; "~20 µm heights scaled to ~850 km (Germany)". Surface-figure metrology at that date showed rms < 0.5 nm after the first polishing loop. Measured roughness after polishing at four sample points: 42, 47, 50, 61 pm rms, by micro-interferometer with ~5 mm field of view. — [Z-EUVL21](https://euvlitho.com/2021/P52.pdf)
- Same program, SPIE 2021 deck: surface control below 30 pm; tilt control below 0.1 nrad; analogy variant "mirror the size of France, no mountain higher than 15 µm"; Si atom diameter 210 pm shown for scale. — [Z-SPIE21](https://asset-downloads.zeiss.com/catalogs/download/smt/2f5250f6-00a1-4d8e-a468-6bf812335b10/high-na-euv-optics_preparing-lithography-for-the-next-big-step.pdf)
- 2024: High-NA mirror surface-figure control below 1 Å; tilt control below 0.1 nrad. — [Z-EUVL24](https://euvlitho.com/2024/P22.pdf)
- Zeiss public analogy: scaled to Germany, the largest deviation ("the Zugspitze") would be ~0.1 mm; a mirror could point at a golf ball on the Moon. — [ZeissEUV](https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/euv-lithography.html); High-NA version: scaled to Germany, measurement accuracy must be 100 µm / largest unevenness < 100 µm — [ZeissHNA](https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/high-na-euv-lithography.html); [ZeissPR24](https://www.zeiss.com/semiconductor-manufacturing-technology/news-and-events/smt-press-releases/2024/high-na-euv-lithography.html)
- ASML's version differs: mirrors scaled to Germany would have a tallest bump of 1 mm; largest mirrors are 1 m across and smooth to tens of picometres. — [ASML, "Lenses & mirrors"](https://www.asml.com/en/technology/lithography-principles/lenses-and-mirrors)
- High-NA mirror size/mass: roughly 2x the diameter and 10x the mass of 0.33-NA mirrors; several hundred kg each; machined "for months". — [ZeissMag24](https://www.zeiss.com/semiconductor-manufacturing-technology/smt-magazine/high-na-euv-lithography.html); [Bits&Chips, P. van Gerven, 2023-12-13](https://bits-chips.com/?p=170332)
- High-NA metrology: mirrors are measured in vacuum chambers ~5 m in diameter; the system-level vacuum test vessel is 5 x 10 m, > 100,000 parts, ~150 t. — [ZeissHNA](https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/high-na-euv-lithography.html); [ZeissMag24](https://www.zeiss.com/semiconductor-manufacturing-technology/smt-magazine/high-na-euv-lithography.html)
- Substrate glass candidates: Corning ULE 7973 (TiO2-SiO2, flame-deposited) EUV Premium grade — zero-crossover temperature user-selectable 15-32 °C (±5 °C tolerance on the spec sheet), CTE radial/axial variation ≤ 10 ppb/°C, mean CTE 0 ± 30 ppb/°C over 5-35 °C, blanks up to 1473 mm diameter. — [Corning ULE 7973 brochure, 09/2019](https://www.corning.com/media/worldwide/csm/documents/7973%20Product%20Brochure_0919.pdf)
- Zeiss thermal-design patent family (PCT/EP2011/062996; US 10,031,423) names ULE (example ZCT 25 °C vs 22 °C reference) and Zerodur (which has a second zero crossing at higher temperature) as mirror materials. — [US 10,031,423](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10031423)
- EUV photons damage bare glass: SiO2 etches at ~0.7 nm/h at ~50 mW/mm² and ~0.3 nm/h at ~20 mW/mm² under EUV + H2, so substrates must be shielded. — [vKampen16](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf)

### Inferences
- My calculation, analogy check: Germany ≈ 850 km N-S. A ~0.4 m 0.33-NA mirror scales by 2.1e6, so 50 pm -> ~105 µm (matches Zeiss's 100 µm). A ~1 m High-NA mirror scales by 8.5e5, so 20 pm -> 17 µm (matches the 2021 "~20 µm"; "France, 15 µm" is the same number with a ~1000 km country). ASML's "1 mm" corresponds to ~1.2 nm on a 1 m mirror and is not consistent with "tens of picometres"; treat it as loose PR. The honest statement: 0.33-NA generation ≈ 50 pm ↔ 100 µm; High-NA ≈ 20 pm ↔ ~20 µm.
- My calculation, figure -> wavefront: a surface error σ gives 2σ of wavefront at near-normal incidence; six uncorrelated mirrors give 2σ√6 ≈ 4.9σ. σ = 90 pm -> 0.44 nm rms (compare "< 0.4 nm" on first NXE:3300 optics, Lowisch 2012); σ = 50 pm -> 0.24 nm; σ = 20 pm -> 0.10 nm before alignment compensation. Low-order terms are partly removable with manipulators; the unaligned residual is what the figure spec really bounds.
- My calculation, MSFR -> flare: total integrated scatter per surface ≈ (4πσ/λ)². σ = 100 pm -> 0.87% per mirror, 5.2% for six; 80 pm -> 3.3%; 50 pm -> 1.3%. This reproduces the 6% spec / ~4% achieved flare of the NXE:3300 generation (section 5) and explains why flare scales as MSFR².
- My calculation, HSFR -> reflectivity loss: Debye-Waller factor exp[-(4πσ/λ)²]; σ = 150 pm -> 1.9% relative loss per mirror; 100 pm -> 0.9%. Scattered light from HSFR leaves the aperture, so it costs throughput rather than contrast.
- The 2011 "champion 59 pm MSFR" vs 2012 table "3100: 130 pm" discrepancy is most likely champion mirror vs generation spec/average; the sources do not say.

### Gaps
- No primary Zeiss source accessed that describes the polishing chain (computer-controlled polishing, ion-beam figuring, magnetorheological finishing) or CGH-based null interferometry with numbers; these are widely stated in secondary literature but unverified here. An AI-generated summary page asserting ULE + Ar ion-beam figuring was found and deliberately not used as evidence.
- Zeiss does not state publicly whether production mirrors use ULE or Zerodur; only patents/vendor brochures indicate candidates.
- Spatial-frequency band definitions for figure/MSFR/HSFR (commonly: figure > ~1 mm periods, MSFR ~1 µm-1 mm, HSFR < 1 µm) were not confirmed from an accessed primary source.
- Absolute High-NA mirror diameter: only "1 m across" (ASML page, not explicitly High-NA) and "2x" statements; the often-quoted ~1.2 m figure was not verified. Exact time to make one mirror: sources say only "months".

---

## 3. System design: mirror counts, 4x vs anamorphic 4x/8x, fields, central obscuration, ring field, transmission

### Takeaway
0.33-NA projection optics are six-mirror, 4x isomorphic, 26 x 33 mm² field, 6° chief-ray angle at the reticle; 0.55 NA forces anamorphic 4x (cross-scan) / 8x (scan) to keep the reticle chief-ray angle near 5.4° so incoming and reflected cones separate, halving the field to 26 x 16.5 mm² on a standard 6-inch mask, and adds a central obscuration (≤ ~20% of pupil radius) to keep mirror incidence angles inside the multilayer bandpass and preserve transmission.

### Cited Findings
- 0.33 NA design values (Starlith 3300/3400): 6 mirrors, λ = 13.5 nm, field 26 x 33 mm², magnification 4x, CRAO 6°, track length 1.65 m. — [Lowisch12](https://euvlsymposium.lbl.gov/pdf/2012/pres/M.%20Lowisch.pdf); [Conradi11](https://euvlsymposium.lbl.gov/pdf/2011/pres/Olaf%20Conradi.pdf)
- Pre-obscuration design study (2012): unobscured 6-mirror NA 0.45 retains ~100% relative transmission but NA 0.60 needs 8 mirrors and drops to < 40% relative transmission; track length 2.2 m; options 26 mm/4x or 13 mm/8x fields. This is the quantitative reason an unobscured High-NA design was abandoned. — [Lowisch12](https://euvlsymposium.lbl.gov/pdf/2012/pres/M.%20Lowisch.pdf)
- Why anamorphic: reticle-side NA = NA/Mag (0.33/4 = 0.0825). At 4x a higher NA needs a larger CRAO (6° -> ~9°) to separate cones, which worsens mask 3D/shadowing; raising magnification only in the scan direction lowers CRAO and angular spread. Options compared: 5.1x/6.3x, 4.8x/7.5x, 4x/8x; 4x/8x chosen. — [Heil15](https://euvlsymposium.lbl.gov/pdf/2015/Oral_Wednesday/Session9_EUV%20Lithography%20Extendibility/S9.2_Heil.pdf)
- Zeiss 2024 statement of the same logic: at 0.55 NA a 6° reticle angle gives overlapping light cones (not acceptable); 5.4° with 8x scan-direction reduction works. — [Z-EUVL24](https://euvlitho.com/2024/P22.pdf)
- A 6° CRAO produces cone overlap above NA ≈ 0.4 at 4x; the High-NA imaging study uses CRAO 5.21°-5.355°. Mo/Si reflectors of 40-50 pairs accept only a small angular range. — [HsuLiu17](https://frontiersin.org/journals/advanced-optical-technologies/articles/10.1515/aot-2017-0024/full); CRAO 5.355° at 0.55 NA also in [La Fontaine et al., Proc. SPIE 13686 (2025)](https://escholarship.org/content/qt0jn39540/qt0jn39540.pdf)
- Field geometry: wafer field 26 x 16.5 mm² (26 mm slit retained) from a 6-inch mask with 104 x 132 mm² pattern area; so two High-NA half-fields per NXE full field. — [Heil15](https://euvlsymposium.lbl.gov/pdf/2015/Oral_Wednesday/Session9_EUV%20Lithography%20Extendibility/S9.2_Heil.pdf); [Z-EUVL17](https://www.euvlitho.com/2017/P23.pdf)
- Instantaneous slit (ring-field arc) for High-NA: reticle 104 x 12.8 mm² imaged to wafer 26 x 1.6 mm². — [Z-EUVL21](https://euvlitho.com/2021/P52.pdf)
- Central obscuration: a hole in the last-but-one mirror (M5 in the 2015 numbering) lets the beam pass; it lowers angles and angular spread on the final mirrors, which raises transmission relative to NXE:3300. Contrast loss is tolerable for obscuration below ~20% of pupil radius (20% used in simulation). — [Heil15](https://euvlsymposium.lbl.gov/pdf/2015/Oral_Wednesday/Session9_EUV%20Lithography%20Extendibility/S9.2_Heil.pdf); obscuration 0.2 in [HsuLiu17](https://frontiersin.org/journals/advanced-optical-technologies/articles/10.1515/aot-2017-0024/full)
- Imaging consequence: first diffraction orders start to fall into the obscuration at 26 nm pitch; deliberately illuminating through it costs ~2.5% dose and can raise NILS ~10%. — [Bilski19](https://asset-downloads.zeiss.com/catalogs/download/smt/f07917ce-b35c-4980-a91d-595e6550eeb9/high-na-euv-imaging-challenges-and-outlook.pdf)
- ASML/Zeiss abstract (van Schoot et al., Proc. SPIE 10957, 2019, DOI 10.1117/12.2514952): the obscuration reduces angular load on the multilayers, keeping transmission and throughput high. — [ADS abstract](https://ui.adsabs.harvard.edu/abs/2019SPIE10957E..09V/abstract)
- Patent-level evidence of design space (Zeiss, priority 2013-2014, US 10,558,026): 8-mirror embodiment with four normal-incidence mirrors (M1, M4, M7, M8) and four grazing-incidence mirrors (M2, M3, M5, M6 at ~80°), obscuration < 15% of NA via a hole in M8, CRAO 5.5°, largest mirror ~650 mm, total reflectivity 10.4%, ~2 m length (that embodiment is NA 0.45, 8x); other embodiments have largest mirrors of 1000-1350 mm. — [US 10,558,026](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10558026)
- System scale: 0.33-NA projection optics ~20,000 parts / 2 t, illuminator ~15,000 parts / 1.5 t (whole optical system > 35,000 parts, 3.5 t, ~1.5 m high). High-NA projection optics > 40,000 parts / ~12 t; illuminator > 25,000 parts / > 6 t; ~7x the volume and mass. — [ZeissEUV](https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/euv-lithography.html); [ZeissHNA](https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/high-na-euv-lithography.html)
- Stage consequence of 8x: wafer stage 8 g (2x NXE), reticle stage 32 g (4x NXE). — [ASML, "5 things you should know about High NA EUV", 2024-01-25](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv)
- Mirror count / transmission, whole tool: a scanner contains about 10 mirrors, so 1% loss per mirror costs ~10% productivity. — [vKampen16](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf). Six projection + four illuminator mirrors, each absorbing > 30%; implied optics transmission ~1.3% (author's own estimate, not an ASML figure). — [T. Shintake, "Can we improve the energy efficiency of EUV lithography?", arXiv:2405.11717 (2024)](https://arxiv.org/pdf/2405.11717)
- Secondary: mirrors collectively absorb ~96% of EUV light. — [Wikipedia](https://en.wikipedia.org/wiki/Extreme_ultraviolet_lithography) (uncited there)
- Transmission trend: Zeiss shows a "factor 3" optics transmission/productivity gain across generations without absolute values. — [Z-EUVL18](https://www.euvlitho.com/2018/P22.pdf)

### Inferences
- My calculation, cone separation: reticle-side half-angle = asin(NA/Mag). 0.33/4 -> 4.73° (< 6° CRAO, fine). 0.55/4 -> 7.9° (would need CRAO ≈ 9°, as on Zeiss's slides). 0.55/8 -> 3.94° (< 5.355°, fine). sin 6° x 4 = 0.418 reproduces the "overlap above NA ≈ 0.4" statement.
- My calculation, transmission: collector (1) + illuminator (~4) + reticle (1) + projection (6) = ~12 near-normal reflections; 0.67^12 = 0.8%, 0.70^12 = 1.4%; with DGL membrane (85%) and pellicle double pass (0.906² = 0.82) this is ~0.6-1.0% of collected in-band light, before pupil-fill/obscuration losses. "A few percent" is therefore generous; ~1% is the defensible order of magnitude. Projection optics alone: 0.67^6 = 9%, 0.70^6 = 11.8% (the patent's 10.4% for eight mirrors is plausible only because four are grazing-incidence with R ~ 80-90%).
- The product High-NA projection optics count is most likely eight mirrors (consistent with Zeiss's patent embodiments and with my unverified recollection of the Migura/van Schoot papers), but this could not be confirmed from an accessed primary source — see Gaps.

### Gaps
- Number of mirrors in the EXE:5000 projection optics and illuminator: not stated in any accessible Zeiss/ASML source in this session. Do not print "8 mirrors" without checking J. van Schoot et al., JM3 16(4), 041010 (2017), DOI 10.1117/1.JMM.16.4.041010, or S. Migura et al., Proc. SPIE 9661, 96610T (2015).
- No published absolute source-to-wafer transmission from ASML/Zeiss was found; values above are third-party estimates or my arithmetic.
- Ring-field radius/arc geometry for 0.33 NA (slit height, curvature) not found; only the High-NA slit dimensions.
- Exact obscuration size in the built EXE:5000 optics (as % of pupil radius/area) not confirmed beyond the "≤ 20% radius" design rule.

---

## 4. Wavefront/aberration specs, in-situ sensing, manipulators, mirror heating, polarization, apodization

### Takeaway
Published system wavefront numbers are sparse: Zeiss reported "< 0.4 nm rms" for the first NXE:3300 customer optics (2012) and afterwards only qualitative "improved wavefront" claims for 3400/3600/3800/5000; thermal aberrations are handled by placing each mirror's ULE zero-crossing temperature at its operating temperature and pre-heating mirrors to that point, with ASML stating mirror-heating mitigation as a feature of NXE:3800E.

### Cited Findings
- First customer NXE:3300 projection optics: wavefront < 0.4 nm rms (achieved, 2012). — [Lowisch12](https://euvlsymposium.lbl.gov/pdf/2012/pres/M.%20Lowisch.pdf)
- Starlith 3600 (NXE:3600D, first delivered August 2020) has improved wavefront and distortion versus 3400; no figure given. — [Z-SPIE21](https://asset-downloads.zeiss.com/catalogs/download/smt/2f5250f6-00a1-4d8e-a468-6bf812335b10/high-na-euv-optics_preparing-lithography-for-the-next-big-step.pdf); [Z-EUVL21](https://euvlitho.com/2021/P52.pdf)
- EXE:5200B projection optics are described as improved over EXE:5000 to reduce aberrations (no numbers). — [ASML EXE:5200B product page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5200b)
- Reference point from a research tool: the Berkeley MET5 (0.5 NA, Zeiss optics) achieves 0.31 nm rms wavefront (λ/44) and flare < 2%. — [La Fontaine et al., Proc. SPIE 13686 (2025), DOI 10.1117/12.3074981](https://escholarship.org/content/qt0jn39540/qt0jn39540.pdf)
- Design-level requirement stated in Zeiss's thermal patent: aberration below 1 nm, preferably below 0.1 nm or 50 pm rms. — [US 10,031,423](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10031423)
- Mirror-heating mechanism and numbers (Zeiss patent simulation for a 6-mirror lens with 16 W at the reticle): steady-state temperature rises of ~4.5 K (M5), ~4.0 K (M3), ~3.5 K (M2), ~2 K (M1), ~0.5 K (M4, M6); up to ~30% absorption per mirror. Mitigation: choose substrate material per mirror with ZCT matched to its operating temperature (adjacent ZCTs differing by > 6 K for > 8 W exposure), and heat mirrors to their ZCT before/without exposure (example: M6 heated by 3.8 K to 25.8 °C) using IR LEDs, fibres, Peltier elements or resistive coatings. — [US 10,031,423](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10031423)
- NXE:3800E: ASML lists mirror-heating mitigation (reducing aberrations, improving stability) plus in-situ measurements and per-wafer optics and stage corrections. — [ASML NXE:3800E product page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-nxe-3800e)
- Academic treatment of the control problem: M. Habets, J. Scholten, S. Weiland, W. Coene, "Multi-mirror adaptive optics for control of thermally induced aberrations in extreme ultraviolet lithography" (2016) compares four adaptive-optics configurations by transient simulation. — [TU Delft repository](https://repository.tudelft.nl/record/uuid:49426006-75d7-4128-bfb9-38fcad1fa017)
- Mirror rigid-body control: tilt control < 0.1 nrad (High-NA) and sub-nrad (3400). — [Z-EUVL24](https://euvlitho.com/2024/P22.pdf); [Z-EUVL19](https://www.euvlitho.com/2019/P24.pdf)
- Independent image-based aberration metrology on an NXE:3100 extracted individual Zernike terms of order 1-36 mλ (e.g. astigmatism 45° +26.6 mλ, trefoil-x -36.1 mλ). — [Z. Levinson et al., "An Image Based Method for EUVL Aberration Metrology", 2014 EUVL Symposium](https://euvlsymposium.lbl.gov/pdf/2014/be6cd471752f428db1b33948393f855c.pdf)
- Imaging quality downstream of the optics (NXE:3400): full-wafer CDU 0.2 nm at best focus; matched-machine overlay 1.2 nm. — [Z-EUVL17](https://www.euvlitho.com/2017/P23.pdf); [Z-EUVL18](https://www.euvlitho.com/2018/P22.pdf)
- EXE:5000 status datapoints: 10 nm half-pitch in resist in spring 2024; 0.6 nm overlay matched to a low-NA tool and ~30,000 wafers exposed on two tools by early 2025; ASML claims 40% higher imaging contrast than NXE. — [Z-EUVL24](https://euvlitho.com/2024/P22.pdf); [SemiAnalysis SPIE 2025 report, 2025-04-14](https://newsletter.semianalysis.com/p/spie2025); [ASML EXE:5000 product page](https://www.asml.com/en/products/euv-lithography-systems/twinscan-exe-5000)
- Polarization: named by ASML/Zeiss as a principal Hyper-NA issue (contrast depends on feature orientation), and the hyper-NA research MET plans full sector-polarization control; a 2025 simulation case used a polarized pencil dipole for 4.5 nm L/S at NA 0.85. — [Industrial News, 2026-10-09](https://industrialnews.co.uk/asml-and-zeiss-outline-next-hyper-na-lithography-architecture/); [La Fontaine et al. 2025](https://escholarship.org/content/qt0jn39540/qt0jn39540.pdf); [Erdmann et al. 2026](https://www.iisb.fraunhofer.de/content/dam/iisb2014/en/Documents/presentations/2026/SPIE-AL-2026-Erdmann.pdf)

### Inferences
- My calculation: 0.4 nm rms = λ/34 = 30 mλ; a "< 0.2 nm" class figure (often quoted for NXE:3400+) would be λ/68 ≈ 15 mλ. The < 50 pm per-mirror figure of the 3400 generation supports ~0.24 nm unaligned system wavefront (section 2), so "~0.2 nm rms" is physically consistent — but it remains unverified as a published spec.
- With ~4 K mirror temperature rises and CTE slopes of order 1-2 ppb/K² for Ti-doped silica (not sourced here), operating within a few K of ZCT keeps expansion at the ppb level; pre-heating converts a time-varying thermal state into a quasi-static one that manipulators can null, which is why it reduces lot-to-lot aberration drift.
- Mirror-induced polarization: near-normal Mo/Si reflections are almost polarization-neutral, but the grazing-incidence mirrors and large angles of High-NA/Hyper-NA designs are not; TM (p) two-beam interference contrast falls as cos(2θ) at the wafer (sin θ = NA), i.e. ~40% of TE contrast at NA 0.55 edge rays and ~-12% (reversed) at NA 0.75 for extreme pitches — hence the Hyper-NA emphasis on polarization (formula is textbook; numbers are my arithmetic).

### Gaps
- No accessible primary source gives the system wavefront rms for NXE:3400B/C, NXE:3600D, NXE:3800E, EXE:5000 or EXE:5200B. The "< 0.2 nm rms for NXE:3400+" figure in the brief is unverified here; candidate primary sources are M. van de Kerkhof et al., Proc. SPIE 10143 (2017), and the Zeiss paper "Performance and characteristics of the NXE:3400 optical system...", Proc. SPIE 10450, 104500D (2017), DOI 10.1117/12.2280545 (both behind the SPIE bot-wall).
- In-situ wavefront sensing (shearing-interferometer "ILIAS"-type sensor, diffuser concepts — cf. Proc. SPIE 10583, 105830S (2018)) and the number/degrees of freedom of mirror manipulators: located by title only, not read.
- Whether EXE:5000/5200 uses active mirror cooling, IR pre-heaters, or deformable mirrors: not confirmed from any primary source; only the generic patent and the NXE:3800E product statement.
- Apodization (pupil transmission non-uniformity from multilayer angle dependence) values: none found.

---

## 5. Flare and out-of-band (DUV/IR) suppression

### Takeaway
Flare spec for the NXE:3300 generation was 6% with ~4% achieved on customer optics; later values are not published in accessible sources, though the Zeiss 0.5-NA MET5 achieves < 2%. Out-of-band control is a chain: grating structure on the collector for 10.6 µm, hydrogen/pellicle absorption, and the dynamic-gas-lock membrane (85% EUV transmission, > 99% DUV and ~80% IR suppression).

### Cited Findings
- Flare: specification 6%; NXE:3100 tools within spec; NXE:3300 customer optics ~4% (expected < 4%). — [Lowisch12](https://euvlsymposium.lbl.gov/pdf/2012/pres/M.%20Lowisch.pdf); [Conradi11](https://euvlsymposium.lbl.gov/pdf/2011/pres/Olaf%20Conradi.pdf)
- MET5 (0.5 NA): flare < 2%. — [La Fontaine et al. 2025](https://escholarship.org/content/qt0jn39540/qt0jn39540.pdf)
- Secondary comparison: EUV flare 4% vs < 1% for ArF immersion. — [Wikipedia](https://en.wikipedia.org/wiki/Extreme_ultraviolet_lithography) (uncited table)
- Out-of-band budget at wafer: IR < 10% of EUV power (≈ ≤ 0.2% at intermediate focus relative to incoming), DUV/EUV < 1%; unfiltered, IR at intermediate focus can be 3-5x the EUV power. Drive laser ~20 kW CO2, ~10% reaching IF without mitigation. — [Lin23](https://www.cambridge.org/core/product/591A22A0E15985426686F8ED0FD013D8/core-reader)
- Collector: 5.5 sr collection, Mo/Si coating near 70%; a rectangular (binary phase) grating in the collector surface with fill factor 0.5 and ~2.65 µm groove depth (λ/4 for 10.6 µm) diffracts IR out of the zero order; demonstrated values 0.04-0.37% residual IR reflectivity for ~4-5% EUV loss (IOF dual-wavelength grating: 0.32% at 10.6 µm, 0.08% at 1064 nm, 64% EUV). — [Lin23](https://www.cambridge.org/core/product/591A22A0E15985426686F8ED0FD013D8/core-reader)
- Dynamic gas lock (DGL) membrane between projection optics and wafer: < 50 nm thick, 85% EUV transmission, > 99% DUV suppression (measured DUV transmission < 0.1%), ~78-80% IR suppression. ASML pellicle: 90.6% single-pass EUV transmission. — [Lin23](https://www.cambridge.org/core/product/591A22A0E15985426686F8ED0FD013D8/core-reader); 85-90% membrane transmission on NXE:3400B also in [Wikipedia](https://en.wikipedia.org/wiki/Extreme_ultraviolet_lithography) citing its ref. 24

### Inferences
- Flare ∝ Σ(4πσ_MSFR/λ)² over mirrors (section 2): going from 100 pm to < 80 pm MSFR accounts for 6% -> ~4% -> ~3%; High-NA mirrors at 42-61 pm MSFR would give roughly 0.15-0.3% per surface, i.e. of order 1.5-2.5% for an eight-mirror system — an estimate, not a published EXE value.
- Mo/Si mirrors reflect DUV (broadband metallic-like reflectance) and IR efficiently, so without the collector grating and DGL membrane the 11-12 mirror train would not filter out-of-band light; the multilayers are a spectral filter only around 13.5 nm.

### Gaps
- Flare values for NXE:3400/3600/3800 and EXE:5000/5200 not found in accessible primary sources.
- Whether production NXE collectors use the grating SPF on every generation and the measured in-tool IR/DUV ratios: only the review article, no ASML primary numbers.

---

## 6. Illuminator: field/pupil facet mirrors, FlexPupil, pupil fill ratio, uniformity

### Takeaway
The Zeiss illuminator is a reflective fly's-eye (field-facet mirror imaged onto pupil-facet mirror, Köhler-type); from NXE:3400 on, each field facet can be switched among many pupil facets (FlexPupil), allowing lossless pupil fill ratios down to ~20% (vs ~40% on 3300/3350), and the High-NA illuminator keeps 20% lossless with ~10% as the stated target.

### Cited Findings
- NXE:3350: 2 pupil facets selectable per field facet, PFR ~40%. NXE:3400: many pupil facets per field facet, PFR ~20%, σ up to 1.0. — [Z-EUVL17](https://www.euvlitho.com/2017/P23.pdf); [Z-EUVL19](https://www.euvlitho.com/2019/P24.pdf)
- Roadmap: NXE:3300 (2012) PFR 40%; NXE:3400 (2016) PFR 20%; High-NA illuminator 20%. — [Z-SPIE21](https://asset-downloads.zeiss.com/catalogs/download/smt/2f5250f6-00a1-4d8e-a468-6bf812335b10/high-na-euv-optics_preparing-lithography-for-the-next-big-step.pdf)
- 0.55 NA: ~20% PFR in the current concept, target ~10% (2024). — [Z-EUVL24](https://euvlitho.com/2024/P22.pdf)
- 20% is the lowest lossless setting; a "fixed" dipole at 14% PFR is lossy. — [Bilski19](https://asset-downloads.zeiss.com/catalogs/download/smt/f07917ce-b35c-4980-a91d-595e6550eeb9/high-na-euv-imaging-challenges-and-outlook.pdf); lossless-to-20% also in the abstract of van Schoot et al., Proc. SPIE 10957 (2019) — [ADS](https://ui.adsabs.harvard.edu/abs/2019SPIE10957E..09V/abstract)
- Applications enabled on NXE:3400: 13 nm half-pitch lines with rotated (22°) dipoles in single exposure; 16.5 nm hexapole (DRAM storage node); 18 nm H/V and contact arrays; 22 illumination settings measured in qualification. — [Z-EUVL17](https://www.euvlitho.com/2017/P23.pdf); [Z-EUVL18](https://www.euvlitho.com/2018/P22.pdf)
- Slit uniformity (NXE:3100/3300 era): ±1% uncorrected, < ±0.5% corrected. — [Conradi11](https://euvlsymposium.lbl.gov/pdf/2011/pres/Olaf%20Conradi.pdf)
- Illuminator mirror count: four mirrors (third-party statement). — [Shintake 2024](https://arxiv.org/pdf/2405.11717)
- NXE:3600D retains a flexible illumination module aimed at low-k1 imaging. — [ASML NXE:3600D product page](https://asml.com/en/products/euv-lithography-systems/twinscan-nxe-3600d)

### Inferences
- "Lossless" means all field-facet channels are redirected into the chosen pupil region rather than blocked; with N field facets and a fixed channel count, the minimum PFR is set by pupil-facet size and count. Going below ~20% with apertures discards light linearly (14% lossy dipole ≈ 30% throughput penalty relative to 20%).
- Low PFR is what makes low-k1 (0.3-0.35) dipole/hexapole imaging and source-mask optimization practical without the throughput collapse of the 3300-era blade-type pupil shaping; it also concentrates heat load on fewer pupil facets and on smaller footprints of the first projection mirrors, coupling this topic to mirror heating (section 4).

### Gaps
- Number of field facets and pupil facets (a few hundred and > 1,000 respectively are commonly quoted) not found in any accessed primary source; do not print counts without one.
- Uniformity and telecentricity specs for NXE:3400+ and EXE not found.
- No quantitative throughput-vs-PFR curve from ASML located.

---

## 7. Contamination control and optics lifetime

### Takeaway
With ~10 mirrors in series, the lifetime budget is ~1% reflectivity loss per mirror, equal to only ~5 atomic layers of carbon or 0.2 monolayer of tin; the tool therefore runs in a low-pressure hydrogen background where EUV-generated atomic H / H2 plasma continuously removes carbon and re-reduces oxidized Ru caps.

### Cited Findings
- Budget: ~10 mirrors; 1% loss per mirror ≈ 10% productivity; 1% corresponds to ~5 atomic layers of C or 0.2 atomic layers of Sn. Absorption references: 10 nm C absorbs ~5%, 1 nm Sn ~10%. — [vKampen16](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf)
- Carbon growth is flux-limited and linear in hydrocarbon partial pressure: ~0.01 nm/day at 1e-12 mbar of C10H22-class species — still requiring mitigation for multi-year life. — [vKampen16](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf)
- Oxidation: residual H2O photodissociates into OH/O that oxidize the cap and, if deep, the multilayer; rate is photon-limited (test condition 1e-6 mbar H2O at 30 mW/mm² on Ru-capped mirrors). Oxidized Ru can be fully reduced by atomic hydrogen, with some residue after deep oxidation. — [vKampen16](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf)
- H2 background suppresses both oxidation and carbon growth; EUV + H2 exposure etched a ~4 nm carbon spot (in-situ "plasma cleaning"). — [vKampen16](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf)
- Hydrogen background pressure: scanners operate in 1-10 Pa H2. — [Wikipedia](https://en.wikipedia.org/wiki/Extreme_ultraviolet_lithography) citing its ref. 255 (secondary)
- EUV path absorption scale: 10 µm of air at STP absorbs ~50% of 13.5 nm light. — [vKampen16](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf)
- Alternative cap materials studied for reflectivity recovery: Ru, TiO2, Nb2O5. — [Yulin et al., IOF](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/poster-presentations/yulin-pxrnms-2016-development-of-xuv-multilayer-coatings-in-iof.pdf)

### Inferences
- Hydrogen is double-edged: the same atomic H that cleans can drive blistering of multilayers and volatilize Sn/Si-containing species (topics flagged by reference titles in Wikipedia's list), so cap/barrier design is constrained by H permeation as well as oxidation.
- The DGL membrane (section 5) is also a contamination barrier: it blocks resist outgassing from reaching the last projection mirrors.

### Gaps
- No published ASML/Zeiss optics lifetime figure (years, or pulses, or % loss per year) for NXE/EXE projection optics found; van Kampen says only "years".
- No primary number for H2 pressure in the projection optics box vs illuminator vs source.

---

## 8. Resolution arithmetic and Hyper-NA (0.75-0.85) feasibility as of 2025-2026

### Takeaway
Zeiss's own table at k1 = 0.3 gives 12.3 nm (NA 0.33) and 7.4 nm (NA 0.55); the product claims of 13 nm and 8 nm correspond to k1 ≈ 0.32-0.33. In October 2026 Zeiss and ASML authors published the first joint system paper on Hyper-NA (NA ≥ 0.75, same 13.5 nm wavelength, ~5 nm half-pitch target), naming depth of focus, polarization, reticle 3D effects and economics as the issues and placing a tool roughly a decade out with no product commitment.

### Cited Findings
- Zeiss table, single exposure at k1 = 0.3: NA 0.25 -> 16.2 nm; 0.33 -> 12.3 nm; 0.45 -> 9.0 nm; 0.50 -> 8.1 nm; 0.55 -> 7.4 nm; (2015 version adds 0.60 -> 6.8 nm). — [Z-EUVL18](https://www.euvlitho.com/2018/P22.pdf); [Heil15](https://euvlsymposium.lbl.gov/pdf/2015/Oral_Wednesday/Session9_EUV%20Lithography%20Extendibility/S9.2_Heil.pdf)
- Product resolution: 13 nm (NXE, 0.33 NA) and 8 nm (EXE, 0.55 NA); 1.7x smaller features, 2.9x density. — [ASML, 2024-01-25](https://www.asml.com/en/news/stories/2024/5-things-high-na-euv)
- k1 = 0.25 limit at NA 0.33 ≈ 10.3 nm; 8 nm at NA 0.55 is k1 = 0.325. — [Bilski19](https://asset-downloads.zeiss.com/catalogs/download/smt/f07917ce-b35c-4980-a91d-595e6550eeb9/high-na-euv-imaging-challenges-and-outlook.pdf); Zeiss roadmap label "8 nm @ k1 = 0.33" — [Z-EUVL24](https://euvlitho.com/2024/P22.pdf)
- Depth of focus scales as 1/NA²: ~64% reduction from 0.33 to 0.55 NA. — [HsuLiu17](https://frontiersin.org/journals/advanced-optical-technologies/articles/10.1515/aot-2017-0024/full); [Heil15](https://euvlsymposium.lbl.gov/pdf/2015/Oral_Wednesday/Session9_EUV%20Lithography%20Extendibility/S9.2_Heil.pdf)
- Hyper-NA primary paper: M. Patra, H. Feldmann, J. T. Neumann, G. Bottiglieri, "Hyper-NA: a system with a numerical aperture of at least 0.75", JM3 25(4), 041807 (October 2026), DOI 10.1117/1.JMM.25.4.041807; topics: resolution potential, reticle 3D effects, polarization. (Citation and abstract-level content via trade press; full text not read. One outlet garbles the author list/affiliations.) — [Semiconductor Engineering, 2026-10-07](https://semiengineering.com/hyper-na-euv-the-next-extension-beyond-high-na-lithography-carl-zeiss-asml/)
- Press-reported content of that paper (secondary): wavelength stays 13.5 nm so source and materials carry over; target ~5 nm half-pitch vs ~8 nm; Zeiss says mirror precision already suffices; tool only slightly larger than High-NA at 0.75 whereas 0.85 would grow the system substantially; reduced usable depth of focus is the main challenge; ~10 years to readiness; ASML has begun development work without a production commitment. — [vlsi.kr, 2026-10-09](https://www.vlsi.kr/en/hyper-na-euv-asml-zeiss-en/); [Industrial News, 2026-10-09](https://industrialnews.co.uk/asml-and-zeiss-outline-next-hyper-na-lithography-architecture/); [IT之家 via ifeng, 2026-10-09](https://tech.ifeng.com/c/8x4t8dw2kce)
- Zeiss's own roadmap chart already carried "≥ 0.75 Hyper NA" in June 2024. — [Z-EUVL24](https://euvlitho.com/2024/P22.pdf)
- Mask-side Hyper-NA geometry used by the research community: 0.75 NA at 4x/8x with 6.7° chief-ray angle; 0.85 NA at 4x/8x with 7.4°; the SHARP actinic microscope (LBNL) resolved 5 nm half-pitch (wafer scale) L/S with these since 2024. — [OSTI 2573790, "Mask-side Hyper-NA EUV imaging on the SHARP microscope", JM3 24(1)](https://www.osti.gov/biblio/2573790)
- Hyper-NA research tool plan (LBNL): 0.75 NA micro-field tool, 30% linear central obscuration, 15 x 150 µm field, 5 nm lines at 10 nm pitch with > 85% contrast, image-stability requirement ~0.35 nm rms (≈ 3x tighter than at 0.55 NA), full sector-polarization control. — [La Fontaine et al., Proc. SPIE 13686 (2025)](https://escholarship.org/content/qt0jn39540/qt0jn39540.pdf)
- Mask 3D at NA 0.75 (16/32 nm pitch cases): mask topography cuts DoF significantly; low-n/low-k absorbers give best DoF and absorber choice matters more than at 0.55. — [Erdmann et al., SPIE AL 2026](https://www.iisb.fraunhofer.de/content/dam/iisb2014/en/Documents/presentations/2026/SPIE-AL-2026-Erdmann.pdf)
- Earlier ASML public framing (2024): NA 0.75 or 0.85 options, around 2030. — [Wikipedia](https://en.wikipedia.org/wiki/Extreme_ultraviolet_lithography) citing DIGITIMES 2024-06-28 and Lee et al., "Hyper-NA EUV lithography: an imaging perspective" (2023) (secondary)

### Inferences
- My calculation, CD = k1·λ/NA with λ = 13.5 nm: 13 nm at 0.33 NA -> k1 = 0.318; 8 nm at 0.55 -> k1 = 0.326. Hard limit k1 = 0.25: 10.2 nm (0.33), 6.1 nm (0.55), 4.5 nm (0.75), 4.0 nm (0.85). A 5 nm half-pitch at NA 0.75 needs k1 = 0.278 — an aggressive, dipole-only regime, which is why polarization and mask-3D control dominate the Hyper-NA discussion.
- My calculation, DOF = k2·λ/NA² (k2 = 1): 124 nm (0.33), 44.6 nm (0.55), 24.0 nm (0.75), 18.7 nm (0.85). The 0.55 -> 0.75 step removes another 46% of focus budget.
- My calculation, reticle cones for Hyper-NA at 8x scan demagnification: asin(0.75/8) = 5.38° (< 6.7° CRAO); asin(0.85/8) = 6.1° (< 7.4°). So 4x/8x can geometrically carry to 0.85 only by raising the chief-ray angle above today's 5.355°, which pushes against the mask multilayer's angular bandpass — the physical reason new mask stacks/absorbers appear in every Hyper-NA study.
- The timeline shifted between 2024 (ASML: ~2030) and the October 2026 paper coverage (~a decade out, mid-2030s); the report should present the later date as current.

### Gaps
- Full text of Patra et al. (JM3 2026) not read: no verified numbers for Hyper-NA magnification, field size, mirror count, obscuration, transmission, required coating changes or polarization-control scheme. Also unread: "Hyper-NA at 13.5 nm: a natural next step to extend single-exposure EUV lithography", Proc. SPIE 13979, 139790T (DOI 10.1117/12.3091734).
- No source found on new projection-mirror multilayer materials for Hyper-NA (e.g. Ru-based stacks); only mask-side absorber/multilayer discussion.
- Annual SPIE "High-NA EUV lithography: current status and outlook" papers for 2025 and 2026 not accessible.

---

## 9. Zeiss manufacturing facts (facilities, investment, volumes, lead times)

### Takeaway
ASML bought 24.9% of Carl Zeiss SMT for EUR 1 billion (announced 3 Nov 2016) and committed ~EUR 760 million more over six years for High-NA; by end-2025 ASML's loans to Zeiss SMT stood at EUR 1.91 billion, and in July 2026 Zeiss opened the first building of a ~25,000 m² Oberkochen expansion as optics capacity became the acknowledged limiter on ASML's EUV output.

### Cited Findings
- 2016 deal: 24.9% stake for EUR 1 billion cash; ~EUR 220 million R&D support plus ~EUR 540 million capex/supply-chain investment over six years; optics NA > 0.5; closing expected Q2 2017; investment mainly at Oberkochen. — [ASML/ZEISS press release, 2016-11-03, as filed on SEC Form 6-K](https://www.sec.gov/Archives/edgar/data/0000937966/000134100416001726/ex99-1.htm)
- ASML financing of Zeiss SMT (from ASML 2025 annual report as reported): loans receivable EUR 1.91 billion at end-2025 (EUR 1.44 billion a year earlier); advance payments EUR 1.19 billion; two EUR 1 billion facilities (Sept 2021, Sept 2024), a EUR 444 million loan (July 2025) and a EUR 212.5 million short-term loan. ASML purchases from Zeiss SMT: EUR 3.33 billion (2023), 3.95 billion (2024), 4.41 billion (2025). Zeiss SMT revenue EUR 5.055 billion in FY to 30 Sept 2025 (+23%). — [Tom's Hardware, L. James, 2026-07-26](https://www.tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output)
- Capacity/expansion: ~25,000 m² of production and production-adjacent space at Oberkochen (ground broken 2022; first building opened July 2026, others staged); multifunction factory under construction in Wetzlar; Oberkochen and Wetzlar are the only sites that build the optical columns. ASML low-NA EUV capacity ~65 systems in 2026, planned +30% in 2027. — [Tom's Hardware, 2026-07-26](https://www.tomshardware.com/tech-industry/zeiss-expands-german-site-that-caps-asmls-euv-scanner-output); [EE Times Japan, 2026-10-29](https://eetimes.itmedia.co.jp/ee/articles/2610/29/news058_2.html)
- Cumulative deliveries: > 140 0.33-NA systems by mid-2021; > 280 0.33-NA optics systems by June 2024, of which close to 20 Starlith 3800; "300+" EUV optics per Zeiss web page (retrieved Dec 2026). — [Z-EUVL21](https://euvlitho.com/2021/P52.pdf); [Z-EUVL24](https://euvlitho.com/2024/P22.pdf); [ZeissEUV](https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/euv-lithography.html)
- High-NA milestones: optical design final and mirror production started by Nov 2018; first High-NA illuminator shipped to ASML 2023-03-31; first projection optics 2023-07-11; first EXE:5000 shipped from ASML 2023-12-21; five 0.55-NA optics sets shipped to ASML by June 2024. — [Z-EUVL19](https://www.euvlitho.com/2019/P24.pdf); [Z-EUVL24](https://euvlitho.com/2024/P22.pdf)
- Workforce/effort: ~2,000 of > 9,349 Zeiss SMT FTE work on High-NA; ~10 million person-hours of R&D; ~1,200 network partners; > 2,000 patents; investment described only as "billions of euros". — [ZeissHNA](https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/high-na-euv-lithography.html); [ZeissPR24](https://www.zeiss.com/semiconductor-manufacturing-technology/news-and-events/smt-press-releases/2024/high-na-euv-lithography.html)
- Time per mirror: "months" (both 0.33 NA and High-NA). — [Zeiss SMT Magazine, "How EUV lithography works"](https://www.zeiss.com/semiconductor-manufacturing-technology/smt-magazine/so-does-euv-lithography-work.html); [ZeissMag24](https://www.zeiss.com/semiconductor-manufacturing-technology/smt-magazine/high-na-euv-lithography.html)
- Field usage context: Intel and ASML said in September 2026 that High-NA tools had processed over 1 million wafers cumulatively. — [EE Times Japan, 2026-10-29](https://eetimes.itmedia.co.jp/ee/articles/2610/29/news058_2.html)

### Inferences
- My calculation: ~280 systems by mid-2024 vs ~140 by mid-2021 implies ~45-50 0.33-NA optics sets per year over 2021-2024; with ASML targeting ~65 low-NA tools in 2026 and ~85 in 2027, Zeiss must be near 65-85 sets per year plus a handful of High-NA sets. This is an estimate; Zeiss publishes no annual output figure.
- The 2016 "EUR 1 billion" is the equity purchase; it is frequently conflated with the separate EUR 760 million R&D/capex support and with the later EUR 1 billion loan facilities (2021, 2024).

### Gaps
- No published number of optics sets per year, or of High-NA sets per year, from Zeiss.
- No published per-mirror cycle time more precise than "months"; no yield data.
- Zeiss press material is internally inconsistent on dates (High-NA "series production 2025" vs "chips from 2026") and on EUV R&D duration (20, 25, 30 years).

---

## 10. Cross-cutting consistency notes for the report writer

### Takeaway
Several widely repeated numbers are either unverified in primary sources reachable here or exist in conflicting versions; use the sourced variant and its date.

### Cited Findings
- Germany analogy conflict: Zeiss 100 µm ([ZeissEUV](https://www.zeiss.com/semiconductor-manufacturing-technology/inspiring-technology/euv-lithography.html)) vs Zeiss High-NA ~20 µm ([Z-EUVL21](https://euvlitho.com/2021/P52.pdf)) vs Zeiss "France, 15 µm" ([Z-SPIE21](https://asset-downloads.zeiss.com/catalogs/download/smt/2f5250f6-00a1-4d8e-a468-6bf812335b10/high-na-euv-optics_preparing-lithography-for-the-next-big-step.pdf)) vs ASML 1 mm ([ASML](https://www.asml.com/en/technology/lithography-principles/lenses-and-mirrors)).
- Reticle angle for High-NA: 9° is the angle that an isomorphic 4x design would need (shown as the rejected case), 5.4° (5.355°) is the adopted anamorphic value — do not report 9° as the EXE chief-ray angle. — [Z-SPIE21](https://asset-downloads.zeiss.com/catalogs/download/smt/2f5250f6-00a1-4d8e-a468-6bf812335b10/high-na-euv-optics_preparing-lithography-for-the-next-big-step.pdf); [Z-EUVL24](https://euvlitho.com/2024/P22.pdf)
- A 2014 academic deck describes the NXE:3100 as a 13-element reflective system (13 reflections), whereas ASML Research says "about 10 mirrors" and Shintake counts 6 + 4. — [Levinson et al. 2014](https://euvlsymposium.lbl.gov/pdf/2014/be6cd471752f428db1b33948393f855c.pdf); [vKampen16](https://www.utwente.nl/en/tnw/xuv/workshops/archive/pxrnms-workshop-2016/oral-presentations/van-kampen-pxrnms-2016-optics-lifetime.pdf); [Shintake 2024](https://arxiv.org/pdf/2405.11717)

### Inferences
- The mirror-count spread (10 vs 12-13) is a counting-convention issue: 6 projection + ~4 illuminator = 10 scanner mirrors; adding collector and reticle gives 12 reflections; some illuminator generations have an additional grazing-incidence element.

### Gaps
- Items requested in the brief that remain unverified against a primary source: system wavefront for NXE:3400+ and EXE; EXE flare; EXE projection mirror count and largest-mirror diameter; facet counts; total transmission; active mirror cooling in High-NA; Hyper-NA optical-design parameters. Primary documents to consult (all SPIE-hosted): JM3 16(4) 041010 (2017); JM3 24(1) 011009 (2025) "Next step in Moore's law: high NA EUV system overview and first imaging and overlay performance"; Proc. SPIE 12953, 129530Q (2024) "EUV optics at ZEISS: status, outlook and future"; Proc. SPIE 11323, 1132308 (2020) "High-NA EUV lithography optics becomes reality"; JM3 25(4) 041807 (2026).

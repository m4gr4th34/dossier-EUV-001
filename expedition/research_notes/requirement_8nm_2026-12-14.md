# Requirement for the 8 nm chapter (Chapter 4): what was read, 2026-12-14

Provenance, not the paper. Search excerpts and product pages, read by an automated reader on 2026-12-14; no person opened them. Every machine figure below is REPORTED (the maker's own claim, or a press relay of it).

## The machine (aperture 0.55, "High NA")

- ASML product pages, TWINSCAN EXE:5000 and EXE:5200B (asml.com, read 2026-12-14). Aperture 0.55 and 8 nm resolution. "40% more imaging contrast than NXE systems". Features "1.7 times smaller" and transistor density 2.9 times higher in a single exposure. The EXE:5200B is rated at 50 mJ/cm² (the wafers-per-hour figure is drawn by script on the page and was not read as text).
- ASML, "5 things you should know about High NA EUV lithography", C. Middleton, 25 January 2024. The optics are anamorphic, and exposure fields are half the size of the NXE's, so a wafer takes twice as many exposures. The critical dimension is 8 nm.
- ASML LinkedIn post (early 2026) and press relays (Tom's Hardware, December 2025; TechPowerUp, 16 December 2025; TechSpot):
  - EXE:5200B: 175 wafers per hour at 50 mJ/cm²; 0.7 nm overlay (the kind of overlay is NOT stated).
  - EXE:5000: 185 wafers per hour at 20 mJ/cm², per Tom's Hardware.
  - ASML's Annual Report 2025, as relayed: the EXE:5200B's throughput is 60% higher than the EXE:5000's.
  - Intel plans to tune it toward 200 wafers per hour.
- Optics, as the makers describe the concept:
  - Heil et al. (Zeiss), "Anamorphic High NA Optics enabling EUV Lithography with sub 8nm Resolution", EUVL Symposium, Maastricht, 7 October 2015. The mask is imaged 8x smaller in one direction and 4x in the other. In this concept the chief ray at the mask is 6 degrees for 8x.
  - van Schoot et al., "High NA EUV lithography: Next step in EUV imaging", Proc. SPIE 10957 (2019), abstract only. The projection optics has a central obscuration, chosen for "minimal impact on imaging".
  - Zeiss patent US 10,558,026 (claims read): an EUV projection optical unit of image-side aperture at least 0.4 with eight mirrors, overall reflectivity above 7%.
- NOT FOUND:
  - whether 0.7 nm is a one-table ("dedicated chuck") or a matched-machine figure;
  - a depth of focus reported for 8 nm lines;
  - the projection optics' real transmission;
  - the stage accelerations.

## What has been printed

- imec, "The case for High NA EUV" (2025): single-print 16 nm pitch lines and spaces (8 nm lines) on the EXE:5000 in 2024, in metal-oxide resist, called "a world record". The article adds that the resolution limit for yielding, industry-relevant structures will be larger.
- imec, "Entering the High NA EUV Lithography era" (2024); ASML–imec press release, 3 June 2024: first wafers with 10 nm lines (20 nm pitch) in metal-oxide resist and 16 nm lines (32 nm pitch) in chemically amplified resist.
- imec press release, 24 February 2025: electrical yield on 20 nm pitch metal lines from single-exposure High NA.
- imec (Tom's Hardware, The Register, August 2024): random logic with 9.5 nm lines (19 nm pitch); random vias at 30 nm pitch.
- imec, 2025 (SPIE Photomask): 20 nm pitch lines with 13 nm tip-to-tip; local CD uniformity 3 nm.
- van Schoot (ASML), EUVL Workshop 2024 slides, euvlitho.com/2024/P3.pdf, excerpt: they assume a 20 nm metal-oxide resist with absorption 15 µm⁻¹.

## The drafter's reading (an inference)

The production use of these machines, by these reports, is metal lines at about 20 nm pitch (10 nm lines) and vias at about 30 nm pitch. 8 nm lines (16 nm pitch) are the maker's stated resolution and a research demonstration.

Following the author's 13 nm ruling ("we are trying to match what ASML can do"), the chapter's requirement is the maker's stated number, 8 nm lines.

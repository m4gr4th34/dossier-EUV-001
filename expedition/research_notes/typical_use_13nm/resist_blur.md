# Resist blur, resolution, dose and roughness of EUV photoresists on 0.33-NA scanners (CAR and MOR)

Research date: 2026-12-13. Access note: every SPIE Digital Library page fetched (proceedings and JM3 landing pages) returned a bot-detection interstitial or an empty abstract field. Only one JM3 paper (Maas et al. 2018) came through as a stored full-text copy. Several imec repository records had empty abstracts. Most figures below therefore come from open full texts (eScholarship/LBNL), symposium slides (euvlsymposium.lbl.gov), imec press pages and ADS abstracts. A secondary commentary source (F. Chen, SemiWiki/Substack) is used only where marked.

## 1. What resist blur values are reported for EUV CAR and MOR, and how is blur defined?

### Takeaway
No source read gives a resist-blur figure for a named production (HVM) resist. The published numbers come from three places: calibrated or analysis models, early research resists, and commentary. The modern figures that are stated as a Gaussian sigma sit at about 3-5 nm. One figure was calibrated on MOR: sigma = 3.35 nm (ASML, 2018). CAR acid blur is put at about 3-4 nm (assumed or projected; no definition given) and 5 nm sigma (commentary). Early (2008) CAR "deprotection blur" point-spread-function values of 15-17 nm use a different metric and resists ten years older than production ones. A design value of 1-1.5 nm sigma is below every figure found.

### Cited Findings
- **MOR, sigma = 3.35 nm (2018):** an analytical model calibrated to experimental 30 nm half-pitch contact-hole data in metal-oxide (non-CAR) resist gives a resist blur of sigma = 3.35 nm. In the same paper's Monte Carlo model, blur is set by quantum efficiency and a maximum electron range, with no single number. The paper reports no acid diffusion length, because MOR has no photoacid generator. Source: Maas, van Lare, Rispens, Wuister (ASML), "Stochastics in extreme ultraviolet lithography: investigating the role of microscopic resist properties for metal-oxide-based resists," J. Micro/Nanolith. MEMS MOEMS 17(4), 041003 (2018), doi:10.1117/1.JMM.17.4.041003 — [JM3 PDF (stored copy)](https://spiedigitallibrary.org/journals/Journal-of-MicroNanolithography-MEMS-and-MOEMS/volume-17/issue-4/041003/Stochastics-in-extreme-ultraviolet-lithography--investigating-the-role-of/10.1117/1.JMM.17.4.041003.pdf)
- **CAR, acid blur 4 nm, assumed (2014):** a mask-bias analysis of 16 nm contacts assumes an acid blur of 4 nm. The paper projects future CAR at 3 nm acid blur plus 2 nm electron blur, and gives an "optimal" line/space blur of about half the half pitch (about 8 nm at 16 nm half pitch) as a design guideline. None of these is defined as sigma or FWHM. The resists are unnamed research CARs ("A", "B", "C"). Source: Naulleau, Anderson, Bhattarai, Neureuther, "EUV extendibility: challenges facing EUV at 1x and beyond," J. Photopolym. Sci. Technol. 26, 697 (2013/2014) — [eScholarship full text](https://escholarship.org/content/qt3c845996/qt3c845996.pdf?t=n4yb59)
- **CAR, "deprotection blur" 15.0-17.3 nm (2008):** the deprotection blur of EH-27 research CAR formulations was extracted as a point-spread-function value by fitting printed contact diameter against dose (the "contact-hole metric"). Values are 15.0-17.3 nm, with a quoted uncertainty of about 1.25-1.75 nm RMS. Changing base or PAG loading did not change the blur significantly. This is a different metric on 2008-era resists, not comparable to a modern sigma. Source: Anderson, Naulleau et al., J. Vac. Sci. Technol. B 26(6) (2008), "Influence of base and photoacid generator on deprotection blur in EUV photoresists..." — [eScholarship full text](https://escholarship.org/content/qt4cp7h9zt/qt4cp7h9zt.pdf?t=q8653n)
- **CAR acid blur sigma = 5 nm; MOR electron blur (commentary):** an illustrative simulation uses Gaussian acid blur sigma = 5 nm for CAR. MOR is given electron blur plus a hypothetical 5 nm sigma "smoothing" blur. Both resists are 40 nm thick (absorption CAR 5/um, MOR 20/um), at 20 nm half pitch and 60 mJ/cm2. This is commentary with assumed values, not a measurement. It cites Leray et al., Proc. SPIE 13424, 1342403 (2025), doi:10.1117/12.3052244. Source: [F. Chen, SemiWiki "Edge roughness differences among EUV resists"](https://semiwiki.com/lithography/360717-edge-roughness-differences-among-euv-resists)
- Measuring photoacid diffusion length is method-dependent. NIST (Kang, Wu, Choi, Prabhu, De Silva, Ober, Macromolecules 2010) showed that it depends jointly on the reaction rate, the trapping constant and the diffusion constant, not on the diffusion coefficient alone, and that a molecular resist had a shorter length than a polymeric one. The page gives no numeric value. — [NIST record](https://www.nist.gov/publications/characterization-photoacid-diffusion-length-and-reaction-kinetics-euv-photoresists-ir)

### Inferences
- "Blur" is not one quantity across sources. It can be a Gaussian sigma (Maas; Chen), an undefined "acid blur" (Naulleau 2014), or a PSF fitted by a contact-hole metric (Anderson 2008). FWHM = 2.355 sigma, so a "3 nm" blur means very different things depending on its definition. A model's blur is also a lumped fit parameter: it absorbs electron blur, acid diffusion, development and sometimes mask or optics errors.
- Taking sigma at about 3-5 nm as what is reported for modern resists, a requirement of blur <= 1.0-1.5 nm (sigma) is about 2-5x below anything found. The dossier's existing 3 nm (if it is a sigma) sits at the low end of the reported range, not above it.

### Gaps
- No calibrated blur for a named production resist was found (TOK, JSR, Shin-Etsu, Fujifilm CAR; Inpria/Lam MOR or dry resist). Calibrated compact models in Prolith, Hyperlith or S-Litho are proprietary, and no published parameter value was found.
- SPIE papers likely to contain such values could not be opened (blocked): e.g. "Measurement and modeling of diffusion characteristics in EUV resist," Proc. SPIE 10809, 108090B (2018), doi:10.1117/12.2502226. Only the title was seen.

## 2. What dose is used for 28-32 nm pitch metal and ~36-40 nm pitch contacts (5 nm / 3 nm nodes)?

### Takeaway
The doses found are from imec and Inpria research, not foundry production. They are about 45 mJ/cm2 for 32 nm pitch metal in CAR, about 33 mJ/cm2 for 36 nm pitch contacts in CAR, and 45 mJ/cm2 combined for 28 nm pitch contacts in MOR (two line/space exposures). Production doses at TSMC or Samsung N5/N3 were not found.

### Cited Findings
- **imec, 2018 (N5 targets):** 32 nm pitch metal-2 lines/spaces and 36 nm pitch contact holes, printed with positive-tone CARs on an NXE:3300 class scanner. Two CARs were identified, at 45 mJ/cm2 (32 nm L/S, logic) and 33 mJ/cm2 (36 nm contacts, memory). The cost-effective target is 20 mJ/cm2. No LWR number is given on the page. — [imec magazine, March 2018](https://www.imec-int.com/en/imec-magazine/imec-magazine-march-2018/imec-pushes-the-limits-of-euv-lithography-single-exposure-for-future-logic-and-memory-applications)
- **imec, Feb 2021:** 28 nm pitch single-exposure line/space (5 nm-node back-end metal) on the NXE:3400. Contact holes at 28 nm pitch were printed with two line/space exposures in Inpria MOx resist at 45 mJ/cm2 combined. The smallest pitch with the NXE:3400 is 24 nm line/space. — [EEJournal / imec news](https://www.eejournal.com/industry_news/imec-pushes-single-exposure-patterning-capability-of-0-33na-euvl-to-its-extreme-limits/)
- A related paper exists: "28nm pitch single exposure patterning readiness by metal oxide resist on 0.33NA EUV Lithography," Proc. SPIE 11609, 116090Q (2021), doi:10.1117/12.2584713. Its authors include Samsung and imec staff. Its abstract field was empty in the record read, so no dose or LWR could be taken from it. — [imec-publications record](https://imec-publications.be/entities/publication/a07222a1-7a83-4bf5-a127-6148133dbef4/full)

### Inferences
- For a 13 nm half-pitch (26 nm pitch) single exposure, research doses run from about 35 mJ/cm2 (MOR, 2015) to 45 mJ/cm2 or more (CAR at 32 nm pitch). This sits beside the chapter's 30 mJ/cm2 rating dose. Real layers at this pitch are probably at or above 30 mJ/cm2 rather than below it. This is an inference; no production figure was found.

### Gaps
- Foundry production doses for N5/N3 metal and via layers are not published in any source read.
- "EUV dose reduction for pitch 28nm line space," Proc. SPIE 13215, 132150K (2024), doi:10.1117/12.3034646 is blocked; only the title was seen.
- A 2025 imec/TSMC paper, Leray et al., "NA0.33 EUV extension for HVM: testing single patterning limits," Proc. SPIE 13424, 1342403, doi:10.1117/12.3052244, has an empty abstract field in the repository. — [record](https://www.imec-publications.be/entities/publication/418218f2-f37c-4a39-9942-da923d7ad34e/full)

## 3. What half-pitch do CAR and MOR resolve at 0.33 NA, and with what LER/LWR?

### Takeaway
On 0.33-NA scanners, MOR resolved 13 nm half-pitch lines at 35 mJ/cm2 (NXE:3300, 2015). imec states 24 nm pitch (12 nm half pitch) as the NXE:3400 limit (2021). Research CARs printed 16 nm half pitch with 3-4 nm LWR (older data, micro-field tools). imec says (2026) that 0.33-NA CAR single print could not reach 22-24 nm pitch.

### Cited Findings
- **Inpria MOR (Kocsis et al., Inpria + imec, EUVL Symposium, 6 Oct 2015):**
  - 13 nm half pitch at 35 mJ/cm2 on the NXE:3300.
  - 18 nm (22P36) and 18 nm half-pitch dots at 33 mJ/cm2 on the NXE:3300, dots with LCDU 2.8 nm (3 sigma).
  - 9.5 nm lines on a 20 nm pitch at about 50 mJ/cm2 with LWR 1.8 nm, and 11 nm half pitch, both on micro-field tools, not 0.33-NA scanners.
  - 17 nm half pitch at 40 mJ/cm2 (micro-field).
  - No blur value is given.
  - [slides](https://euvlsymposium.lbl.gov/pdf/2015/Oral_Tuesday/Session8_EUV%20Resist%203/S8.1_Kocsis.pdf)
- **Inpria MOR (SPIE 9779, 977904, March 2016, doi:10.1117/12.2219527; abstract only read):** 13 nm L/S had been shown at 35 mJ/cm2, with extendibility claimed to 10 nm half pitch. The abstract gives no LWR. — [ADS abstract](https://ui.adsabs.harvard.edu/abs/2016SPIE.9779E..04S/abstract)
- **Research CARs (Naulleau et al., 2014):**
  - 16 nm half pitch L/S.
  - Resist A: LWR 3.1 nm, sensitivity 30 mJ/cm2.
  - Resist B: LWR 4.0 nm, sensitivity 20 mJ/cm2.
  - Contacts: 3-sigma CDU 2.85 nm at 20 nm half pitch and 3.3 nm at 18 nm half pitch (Resist A, 70 mJ/cm2).
  - [eScholarship](https://escholarship.org/content/qt3c845996/qt3c845996.pdf?t=n4yb59)
- **imec, Sept 2026:** single high-NA exposure in CAR at 22 nm pitch L/S. The article contrasts this with 0.33-NA CAR single print, which could not reach these pitches. — [EEJournal / imec](https://www.eejournal.com/industry_news/imec-demonstrates-the-extension-of-chemically-amplified-resists-for-high-na-euv-lithography/)

### Inferences
- 13 nm half-pitch lines at 0.33 NA are at the edge of single exposure. MOR printed them in research in 2015. HVM layers in public reporting sit at 28-30 nm pitch or coarser.

### Gaps
- No HVM LWR/LER figures (unbiased LWR at 28 nm pitch) from 2022-2026 could be read; the SPIE pages were blocked.
- Lam dry-resist figures (28 nm pitch, Jan 2025 press) were not read in detail. The IBM paper "28P LS dry resist process flow co-optimization at low NA EUV" returned a 404.

## 4. What do resist-modeling papers use as blur for EUV CAR?

### Takeaway
Analysis papers use about 3-5 nm (sigma or undefined) for modern resists: 3.35 nm sigma calibrated for MOR (ASML 2018), 4 nm acid blur assumed for CAR (LBNL 2014), and 5 nm sigma in commentary simulations. No published Prolith, Hyperlith or S-Litho calibration value was found.

### Cited Findings
- 3.35 nm sigma, MOR, calibrated to 30 nm half-pitch contacts — [Maas et al. 2018](https://spiedigitallibrary.org/journals/Journal-of-MicroNanolithography-MEMS-and-MOEMS/volume-17/issue-4/041003/Stochastics-in-extreme-ultraviolet-lithography--investigating-the-role-of/10.1117/1.JMM.17.4.041003.pdf)
- 4 nm acid blur, CAR, assumed (3 nm projected plus 2 nm electron blur) — [Naulleau et al. 2014](https://escholarship.org/content/qt3c845996/qt3c845996.pdf?t=n4yb59)
- 5 nm Gaussian sigma for CAR acid blur (illustrative) — [Chen, SemiWiki](https://semiwiki.com/lithography/360717-edge-roughness-differences-among-euv-resists)

### Inferences
- A requirement set "to what production uses" would be about 3-5 nm sigma on this evidence. That supports keeping 3 nm as the realistic value, and treating blur <= 1.0-1.5 nm as a package beyond anything reported (a wall), not as a target production meets.

### Gaps
- Vendor-calibrated model parameters are proprietary. Chris Mack's lithoguru articles were not reached within the search budget.

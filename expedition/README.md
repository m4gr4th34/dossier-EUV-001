# expedition/ — how Chapter 1 was researched

Provenance, not the paper. The paper is `editions/index.source.html`; the audit trail is
`editions/dossier.source.html`.

- `research_notes/` — six raw note files from parallel AI research passes run on
  2026-12-08 (light source; optics; stages, metrology and overlay; mask, resist and
  stochastics; product specifications and roadmap; systems integration). Each lists its
  sources with full identity and ends each section with what it could NOT verify.
- `CH1_RESEARCH_REPORT.md` — a synthesis written from those notes alone, tagging every
  number as SPEC / DEMO / TARGET / PRESS / ANALYST / RESEARCH / PATENT / CALC / UNVERIFIED.

**These files are intermediate products and are not corrected in place.** Where they
disagree with the chapter, the chapter is the later and reviewed text. Known problems,
found by the adversarial review and fixed in the chapter but still present here:

1. The report cites the Fractilia/Intel measurement (local CDU 2.09 nm vs 0.33 nm) as
   evidence that correction loops have pushed systematic error below the stochastic floor.
   The data are from an EUV + self-aligned-double-patterning flow, measured on 8 nm
   segments; they show the size of the random term and say nothing about scanner correction.
2. The report counts twelve reflections after intermediate focus; the collector is already
   inside the power quoted there, so the count is eleven.
3. The report treats 96 fields per wafer as an unsourced assumption; ASML's 2023 slides
   state "96 full fields" as the throughput condition.
4. The report's root-sum-square decomposition of ASML's overlay figures treats two
   acceptance targets and one stated capability as independent measured terms.
5. The source notes estimate collector use at 10–12 gigapulses a month; at 50 kHz one
   gigapulse is 5.6 hours (the report already corrects this).
6. The report's suggested mapping of its tags onto the dossier's labels (vendor SPEC from
   a primary document = ESTABLISHED) was NOT adopted: in the chapter every vendor figure is
   REPORTED.

All sources were read by automated page readers; several only as slides, abstracts or
press relays. Nothing here was opened by a person.

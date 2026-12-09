# CLAUDE.md — the single constitution for this dossier

Claude Code reads this automatically; it is ALSO the constitution for the
strategy-room project chat (point the Project Instructions here). These rules
are non-negotiable and apply to every session.

## How this works (the pre-release operating model)

Before release, this repo is a **build-as-we-go shared drafting surface, not a
publication.** Rough drafts, ballpark numbers, and loose forecasts are welcome
from the very start — that is the intended way to work, not a violation. The
verification labels exist precisely so unfinished content can live in the open
honestly: a claim's label tells the reader exactly how finished it is.

Fill the editions early with clearly-labeled draft content and refine it in
place. **Do not quarantine draft material into side pages** — put it in the
self-explaining front door and the audit-trail edition where it belongs, wearing
an honest label, and sharpen it as you go.

The one rule that makes this safe: **loose content must carry its honest label
from the moment it lands — an unlabeled ballpark number is the violation, a
labeled one is not.**

## Doctrine (non-negotiable)
- The rule is not "everything is verified." The rule is **"every label is
  true."** Every claim's status in claim_ledger.csv must be true; claims
  nobody — human or machine — has verified are labeled OPEN-UNVERIFIED and
  posted as open challenges with named credit, never asserted.
- Manuscript language must match ledger status: unverified claims say
  "is expected to" or "we conjecture", never "yields" or "is".
- When a verification check fails: **fix the paper, never widen the tolerance.**
  Before any commit, run `python verification/verify_numbers.py`; if any check
  fails, fix the manuscript or the model — never the tolerance. Any change to a
  number updates every copy in lockstep — the manuscript prose, verify_numbers.py,
  and the index.html JS console (generated, never hand-edited; data/thresholds live in `avenues.json`, verdict baked from `verify_numbers.py`) — and all must agree.
- The author reviews by **consistency and reality checks on end results,
  not re-derivation** — stated publicly in the acknowledgments. Surface
  anything that looks inconsistent rather than smoothing it over.
- One falsely-labeled claim kills the format's credibility. Guard it.
- **Every chapter is readable in full.** No load-bearing content — a citation, a claim, a
  definition — back-references an earlier chapter ("see Chapter N"). A sealed, independently-DOI'd
  chapter carries its own meaning, because a reader may land on it alone. Guard it.
- **OPEN-CAVEATED** — a claim that is established, but only under an explicitly
  stated restriction. The gap is one of verification WORK, not truth: the
  result holds within its stated scope, and closing the caveat (extending the
  derivation, computing the general case) is bounded work that could be done.
  NOT for claims whose truth hinges on a contingent external fact that may or
  may not hold — those are OPEN-UNVERIFIED. The test: can the gap be closed by
  doing more verification work? → OPEN-CAVEATED; does the claim instead depend
  on a fact that must be true but isn't established? → OPEN-UNVERIFIED. Unlike
  OPEN-UNVERIFIED, an OPEN-CAVEATED claim IS verified within its scope (true,
  with a caveat), not merely unverified; unlike EXPLORATORY-CONJECTURE, it
  asserts a truth value (within scope) rather than none. Worked example: a
  result proven only for the Gaussian case is OPEN-CAVEATED (the general case
  is more verification work); a result that holds only assuming the measured
  range is accurate is OPEN-UNVERIFIED (it hinges on a contingent fact — the
  measurement — that has not been verified).
- **EXPLORATORY-CONJECTURE** — deliberately speculative material for gedanken
  experiments and idea exploration. Asserts NO truth value. Admissible only if
  it (a) states its premise — the explicit "if"; (b) predicts a distinct,
  measurable signature that would distinguish it from the alternatives; and
  (c) names its cost — the conservation law or principle it strains, the energy
  density or exotic ingredient it implies, and what it cannot explain. A
  conjecture that predicts nothing and costs nothing is cut. Quarantine rule:
  exploratory-conjecture material lives ONLY in a clearly-labeled exploratory
  section — never in the abstract, the main results, or the claim ledger except
  as a row explicitly tagged EXPLORATORY-CONJECTURE, and it may never be used as
  a premise for a claim of any higher verification status. It is a sandbox with
  walls, not a loophole.
- **REPORTED — NON-SCIENTIFIC SOURCE, UNCORROBORATED** (provenance label — rarely
  used; included for completeness. Applies mainly to dossiers investigating
  phenomena where non-scientific reports are part of the landscape; most dossiers
  will never need it.) A reported observation or claim recorded in the dossier for
  completeness or to flag a question worth investigating, originating from a source
  that does not meet evidentiary standards — no published methodology, no raw or
  instrumented data, no independent corroboration, no peer review (e.g.
  entertainment media, anecdote, social media). It asserts no truth value and is
  explicitly NOT the author's claim. This label sits on a different axis from the
  others. The verification ladder (verified → OPEN-CAVEATED → OPEN-UNVERIFIED →
  EXPLORATORY-CONJECTURE) measures how well-backed a claim the author is making or
  exploring. This label measures provenance — where a reported item came from — for
  material the author records but does not adopt. It is a tag on origin, not a rung
  on the ladder.
  Admissibility requirements (all mandatory): (1) The source is named explicitly
  and its non-scientific nature stated plainly. (2) Mundane-explanation wall: where
  an ordinary candidate explanation exists, it must be stated with at least equal
  prominence to the reported anomaly. Where no ordinary explanation is known, that
  absence must itself be stated ("no ordinary explanation has been identified") —
  never left as an implied void, because an unexplained-by-omission report reads as
  significance it has not earned. Recording an anomaly while suppressing its
  plausible ordinary explanation is inadmissible one-sided framing. (3) Premise wall
  (inherited from EXPLORATORY-CONJECTURE, in full): it may never serve as a premise
  for any higher-status claim, never enters the abstract or main results, and lives
  only in a clearly-walled "reported anomalies" register, visibly separated from the
  physics. Its function is to inform which questions to ask; it gets no vote on any
  claim's verification status.
  Boundaries: vs. CITE — CITE means a real, evidentiary source supports the claim (see the CITE requirements below).
  This means the source explicitly does not meet that bar; the non-evidentiary
  provenance is the whole point. vs. OPEN-UNVERIFIED — OPEN-UNVERIFIED is the
  author's own asserted claim, merely unchecked. This is someone else's reported
  claim from a non-evidentiary source — a provenance problem, not an
  unfinished-verification one. vs. EXPLORATORY-CONJECTURE — conjecture is a
  structured physics hypothesis (premise / predicted signature / named cost). This
  is a raw reported observation with no such structure; it makes no hypothesis at
  all.
  Worked example: A recurring EM signal reported only on a television program →
  REPORTED — NON-SCIENTIFIC SOURCE, UNCORROBORATED, with the source named, its
  non-scientific nature stated, and the mundane candidate (e.g. uncharacterized RF
  interference, or that no instrumented measurement exists to assess it) stated
  alongside with equal prominence.
- **CITE** — a real, evidentiary source supports the claim, presented so the reader never needs to
  leave the page or hunt another chapter to know what it is or what it showed.
  Admissibility requirements (all mandatory): (1) full identity — authors, venue, year, and a
  resolvable id (DOI or arXiv); (2) a one-to-two-sentence plain-language summary of what the work
  actually showed and why it matters here; (3) both are re-stated fresh in every chapter the work
  appears in — never "see Chapter N," never a back-reference. This is the citation-level application
  of *every chapter is readable in full*: a sealed, independently-DOI'd chapter must carry the full
  identity and meaning of its own sources, because a reader may land on it alone.
  Boundaries: vs. REPORTED — CITE is evidentiary (primary or triangulated); REPORTED is an
  interested-party claim, cited for provenance not proof. Worked example: a chapter reusing a source
  from an earlier chapter re-writes that source's full cite card in place — same identity, a summary
  foregrounding what matters *here* — rather than pointing back.
- **FORECAST** (a claim TYPE, not a status) — a labeled author estimate
  (subjective probability/judgment) with stated reasoning and a mandatory dated,
  falsifiable signpost; it has no executable check, so its verifier IS the
  signpost. A FORECAST's status stays OPEN-UNVERIFIED until its signpost date
  resolves it true or refuted.

## What this project is
The strategy room for **Dossier EUV-001 — How ASML's EUV Scanner Earns Its
Nanometre: how, exactly, ASML reaches its lithography specifications, subsystem
by subsystem, and whether one mechanism (nested measure-and-correct loops)
explains it.**
Connected repo: this synced repository. The dossier's two reading
surfaces (the self-explaining front door and the audit trail), its manuscript, its
verification script, and its claim ledger all live here.

## Standing context (edit per dossier)
- Shape: survey, apparatus-first. Chapter 1 is a WORKING DRAFT produced by an AI
  system in one session on 2026-12-08 as a capability test. **The author has not
  reviewed it.** No release, no DOI, nothing frozen. Section 08 (first-principles
  reality checks) was added the same day, after the referee pass, at the author's
  request; it has NOT been red-teamed. Sections 09 (requirements tree) and 10 (small-field design) likewise.
- Open claims by ledger id: `T1` (the steering conjecture — the dossier's central
  claim, OPEN-UNVERIFIED; stated so it can fail: uncorrected error at least ten
  times specification, loop by loop); `S7` (wall-plug efficiency rests on an
  analyst estimate); `S8` (the published efficiency chain leaves 12–20%
  unaccounted for); `O3` (factor of ~3 between mirror-chain transmission and
  delivered power — now split by `K3` into ~1.6 idle time and 1.4–2.3 of
  unidentified optical loss); `O6` (current-tool wavefront, flare, EXE mirror count and size
  — NOT asserted); `M3` (control architecture now sourced from Heertjes et al. 2020; budgets,
  settling times and named-machine scan speeds still unread); `K7` (600–1,000 W
  needs more laser power than the 40 kW TRUMPF describes, at 2019 efficiencies);
  `K8` (EXE delivers about the same share of light as the six-mirror NXE, which
  sits badly with eight mirrors); `M5` (the machine's
  share of on-product overlay is 41% or 64% depending on an unknown addition
  rule). OPEN-CAVEATED: `O5`, `P2`, `Q1b`, and the section-08 plausibility
  estimates `K1`–`K5` (each is "the size physics allows", never "right"; scan
  speed ~0.3 m/s at 20 mJ/cm² and 0.60% doorway-to-wafer transmission are
  inferred from the NXE:3400C's two throughputs, slit width and mirror properties
  assumed). `K6` is
  REPORTED (ASML engineers' own wafer-heating reduction factors, ~10x and ~6x).
  Section 09 is a REQUIREMENTS TREE (blueprint level one of five): `B1`–`B9`
  OPEN-CAVEATED derived requirements under the dossier's own allocation (ten
  equal overlay shares of 0.28 nm) — a reference design, NEVER to be worded as
  ASML's budget; `B0` (OPEN-UNVERIFIED) conjectures the real budget is of that
  scale. Next planned step: level two, loop-by-loop architecture tested by
  simulation. Section 10 changes the aim, at the author's direction
  (2026-12-08): reproduce the RESULT, not ASML's machine. `C0` (OPEN-UNVERIFIED)
  conjectures a two-mirror small-field scanner, ~1 wafer/hour; `C1`–`C4`
  OPEN-CAVEATED ratios; `C5` VERIFIED precedent (Berkeley MET5, excerpts only).
  This no longer fits the dossier's title — consider freezing Chapter 1 and
  giving the design its own chapter. **The author then required comparable
  speed (2026-12-08) and asked the drafter to proceed without hand-holding:
  the staged plan is `expedition/BLUEPRINT_PLAN.md` — READ IT and continue
  from its status table.** Stage 1 (optics) is started: `D1` (OPEN-CAVEATED)
  is an independent ray trace of a public six-mirror prescription (NA 0.25), code in
  `blueprint/optics/`; `D2` explores it (cannot be opened to NA 0.33: beams hit M6 by 27 mm;
  ~2 ppb curvature stability per mirror). A public NA 0.30 table (US 7,375,798)
  is OCR-corrupt and untraced. **Author's ladder (2026-12-08): do 17 nm
  (NA 0.25, the verified design) end to end first, then 13 nm, then 8 nm** —
  see the plan's resolution ladder. Stage 2 first pass: `E1` (OPEN-UNVERIFIED)
  was REVISED after sourcing (Cymer US 7,394,083): spectral filtering over-counts by only x1.2-1.3; x1.1-1.9 of the missing light is still unexplained.
  Stage 4 first pass: `E2` (OPEN-CAVEATED) is a simulated stage scan,
  `blueprint/stage/servo.py`; second pass `E4` (`blueprint/stage/flex.py`): one flexible mode and the mask stage - REVISED after the second referee pass: a 1 kHz mode works at 300 Hz with a narrow notch and snap feedforward but the notch fails if the mode is 3% ABOVE the notch; steady error 0.04-0.09 nm; feedforward leads by 1.5 samples. Stage 5 second pass `E5` (`blueprint/heat/wafer.py`): in-slit movement 3-6 nm (11-20x the share, not B6's 56x); 10 mm plates cut only 2x, 2.5 mm plates 6x. Overlay roll-up `E6` (`blueprint/budget/overlay.py`): REVISED: 3 terms simulated, 2 sized (`E7`, OPEN-UNVERIFIED, `blueprint/budget/terms.py`), 5 still allowances; 0.73 nm in quadrature vs 0.9, 2.1 as a plain sum; this does NOT show the budget closes; the lower rungs are only ~1.3x looser. Throughput refit `H4` (OPEN-UNVERIFIED, `blueprint/throughput/fit.py`): 0.24-0.28 m/s, 1.2-1.45 W, 0.50-0.58% - supersedes K3's 0.60%. Image estimate `E8` (OPEN-CAVEATED, `blueprint/imaging/aerial.py`): lines print only with DIPOLE illumination (contrast 0.81 vs 0.14 evenly lit); a 0.49 nm wavefront shifts lines 0.9 nm, so mirrors must reach ~0.04 nm each and overlay needs an eleventh term. Illuminator outline `G4` (OPEN-UNVERIFIED, `blueprint/light/chain.py`): tiltable field facets + pupil facets, dipole by steering (plasma etendue fits 9x); reflection count 1.2-3.7% vs fitted 0.50-0.58%, a factor 1.2-5.8 unexplained (1.2-2.8 with the four illuminator mirrors stated in arXiv:2405.11717) - design adopts the fitted ~0.5%. Mask model `E10` (OPEN-UNVERIFIED, `blueprint/imaging/mask3d.py`): double-pass thick mask, 20% poles: rung 1 steepness 2.3; rung 2 at 9.3 degrees prints 14.4 nm (2.0) but NOT 13 nm (1.2) - the recovered NA 0.30 design is a 14 nm machine. Remaining overlay terms `E9` (OPEN-UNVERIFIED): 8 sized, 3 allowances with specs; 0.70 nm in quadrature, 2.0 plain sum. Stages 3, 5, 6 first pass: `E3` (cooling plate),
  `G1` (source budget), `G2` (measurement budgets), all OPEN-CAVEATED; `G3`
  (OPEN-UNVERIFIED) is the first-rung design conjecture with evidence classes.
  Stages 7, 8 first pass and a stage-10 draft: `H1` (vacuum, mask), `H2`
  (throughput model reproduces 170/135 wph within 5%), `H3` (risk register,
  the DRAFTER's ranking - mirrors first). Mirror evidence moved X -> N: `J1`
  (Nikon EUV1, NA 0.25, 0.4 nm RMS, REPORTED, abstract only), `J2` (Berkeley
  at-wavelength interferometry, 0.038 nm reference accuracy). Single-mirror making is 'reported by makers' (between N and D; NOT 'demonstrated' - second referee pass): `J3` (Zeiss 2007: 0.04/0.13/0.07 nm, test to 20 pm), `J4` (Zygo 2013: 0.10 nm on an NA 0.5 asphere), `J5` (LLNL 1998 targets), `J6` (OPEN-CAVEATED derived sizes); the RECIPE is unpublished craft - a wall reading cannot close. Higher rungs: `L1`
  (REPORTED) - no readable public unobscured NA 0.33 prescription found; leads are
  the NA 0.30 Zeiss table and obscured free-form Zeiss designs at NA 0.5+. The
  unattended chain of four runs ENDED 2026-12-08. Then, on the author's go-ahead,
  the Zeiss NA 0.30 table was RECOVERED and verified by ray trace: `D3`
  (OPEN-CAVEATED; 0.21-0.25 nm after refocus; `blueprint/optics/zeiss_us7375798_table14_recovered.json`).
  `D4`: it is unobscured (10.7 mm clearance) and tolerances are like the 0.25 design's,
  BUT it lights the mask at 9.3 degrees (production: 6); `D5` (OPEN-UNVERIFIED) estimates
  shadowing and coating fall-off ~1.5x worse and conjectures the rung still stands. Third rung on paper: `D6` (now OPEN-UNVERIFIED: not reproduced at the field's inner edge, table unchecked) traces an eight-mirror, rotationally symmetric, obscured NA 0.5 4x design (US 8,004,755 FIG. 11; `blueprint/optics/trace_obscured.py`): mag, NA, obscuration 35% vs 36% reproduced; wavefront 0.08 waves vs the patent's 0.044, a gap within the table's printed precision (re-rounding gives 0.05-0.20). NOT the anamorphic production design - free-form tracing is still unwritten.
  **Author 2026-12-08 evening: "keep going until you hit something undiscovered, stop
  waiting on me at every step" - work the plan's QUEUE without pausing; stop only at
  a genuine wall or for releases/forecasts.** **Author 2026-12-09: "Don't stop until
  ... you can say 'I have a blueprint!'" - the bar is the ACCEPTANCE TEST A1-A8 in
  `blueprint/BLUEPRINT.md` (v0.2: A1-A12, NO criterion passes); work QUEUE 2 in the plan
  through self-scheduled runs; never declare a blueprint unless A1-A8 pass; whether
  a built machine would compete stays the author's FORECAST.**
  A THIRD hostile-referee pass (fresh AI session, 2026-12-09) covered everything added
  after the second: 18 findings, 9 major, 15 resolved, 3 open. WITHDRAWN as a result:
  H4 superseding K3 (range is now 0.49-0.64%); E7's 190 Hz servo and 60 Pa mask figures;
  E8's '0.04 nm mirrors' and 'eleventh term'; E9's 'eight sized terms' (overlay is 0.90 nm
  vs 0.9: does NOT close); E10's 'a 14 nm machine'; G4's light gap (now 1.4-3, four
  illuminator mirrors adopted). E5 and E8 lowered to OPEN-UNVERIFIED. NEW MAJOR, OPEN:
  the traced designs' own residual (0.16-0.39 nm) exceeds the system budget assumed.
  Chain 2 run 3: `D7` (OPEN-CAVEATED, `blueprint/optics/reopt025.py`) - local re-optimisation of
  the NA 0.25 design improves the mean residual only 0.27 -> 0.17 nm (0.31 at field edges) and
  stalls: a well-corrected prescription is a WALL (needs lens-design methods or unpublished
  modern prescriptions). A first run overfitted its ray sampling and was caught by raytrace.py.
  Chain 2 run 4: `E10` REPLACED by a rigorous coupled-wave mask calculation (`blueprint/imaging/rcwa.py`,
  OPEN-CAVEATED; validated: 74% bare mirror, thin-film identity, energy, convergence, published 1.29%/156 deg
  absorber reference). Rung 1 at 4 deg: steepness 2.2-2.6. Rung 2 at 9.3 deg: 14.4 nm 1.8-2.0, 13 nm 0.8-1.3
  (the steep pole sits where the mirror reflects poorly); at 6 deg both would be fine.
  Chain 2 run 5: `E11` (OPEN-CAVEATED, `blueprint/imaging/focus.py`) - rung-1 depth of focus 150-290 nm for
  steepness above 2, against a REPORTED 60 nm focus control; not a focus budget. `H5` (OPEN-UNVERIFIED,
  `blueprint/light/heat.py`) - absorbed in-band power per element, bracketed backward/forward (mask 5.5-41 W).
  The Standing-context sentences above about E6-E10, G4 and H4 predate this pass: where
  they differ, the ledger rows and BLUEPRINT.md v0.2 are right.
  A SECOND hostile-referee pass (fresh AI session, 2026-12-08, under the author's
  'stop waiting' instruction) covered sections 08-10 and all three rungs: 25 findings,
  13 resolved, 12 open (largest open: K3's light budget conflicts with the throughput
  model H2; K3 and D6 lowered to OPEN-UNVERIFIED; C5, J2, J5 lowered to OPEN-CAVEATED;
  E4's 2 kHz requirement and the 'fourfold looser' ladder claim WITHDRAWN). The
  corrections themselves are unreviewed. EXPLORATORY-CONJECTURE: `X1`, walled in
  section 12. FORECAST: `F1`–`F5`, PROPOSED by the AI drafter and not yet the
  author's — adopt, change or delete each before any release.
- REPORTED is load-bearing here: every ASML / Zeiss / Trumpf specification and
  every press-relayed figure is REPORTED, never ESTABLISHED, however primary the
  document. ESTABLISHED is reserved for independent peer-reviewed physics and for
  arithmetic the checks recompute. Do not promote a vendor number without an
  independent measurement.
- Red team: one hostile-referee pass (fresh AI session, 2026-12-08), 21 findings.
  `editions/dossier.source.html` publishes 63 RESOLVED and 44 OPEN (including
  drafting catches and the items raised by the later section 08). The largest open one is a doctrine question for the author:
  the constitution walls REPORTED material out of the abstract and forbids it as a
  premise, but here vendor specifications ARE the subject; the chapter attributes
  every vendor number in place and makes derived claims conditional. Decide
  whether that reading stands or whether this dossier needs its own label.
- The verification debt is mostly READING. The SPIE Digital Library turned away
  the automated readers. The documents that would close most open rows: van Schoot
  et al., JM3 16(4) 041010 (2017); van Schoot et al., JM3 24(1) 011009 (2024);
  Proc. SPIE 12953 129530V (2024, >500 W source); Butler, IEEE Control Systems
  Magazine (2011); Patra et al., JM3 25(4) 041807 (2026, Hyper-NA). READ since
  the first draft: Heertjes, Butler et al., ACC 2020 (doi:10.23919/ACC45564.2020.9147464),
  from a licensed PDF the author supplied — cite it, never commit the PDF. The Reuters originals for the 1,000 W source
  (23 Feb 2026) and the Shenzhen prototype (17 Dec 2025) were also not read.
- Known conflicts kept visible, not merged: NXE:3800E 220 vs 230 wph; EXE:5200B
  175 (rated) vs 135 (acceptance) vs 125 (stitched) wph; source repetition rate
  50 vs 60 kHz; pre-pulse wavelength (CO2 vs 1 µm); stage accelerations (ASML
  pages disagree); four versions of the "Germany" mirror analogy; stage sampling
  5 kHz (Heertjes et al. worked example) vs 20,000/s (ASML page); machine mass
  64,380 kg (Heertjes et al.) vs 150–200 t (press).
- Machinery that differs from the template (candidates to prove here, then
  promote upward): (1) numeric claims are DECLARATIVE — `avenues.json` →
  `checks.numeric` holds `{label, expr, lo, hi}`; `verification/verify_numbers.py`
  and `buildChecks()` in `skin/edition.html` both evaluate the same expression
  strings with the same closed vocabulary, so prose/Python/JS cannot drift.
  Changing a number = edit the prose AND that one entry. (2) `figures/qcwall.js`
  is vendored from dossier-QC-003 (type `"qc"`: lines / budget / ruler). (3) The
  figure runtime is loaded from the `foot` slot, NOT `head_extra`: in the skin
  `{{head_extra}}` sits inside `<style>`, where a `<script>` tag is inert text.
- Two template-level defects found while building (not fixed here — they belong
  upstream): inline `span.math` cannot pass `render_markdown.js` once KaTeX has
  rendered it (the regex stops at the first nested `</span>`); and a go-deeper
  drawer whose prose is interleaved with equations fails `verify_projection.js`
  (the drawer body is one atom) — put the prose first and the equations last.
- `expedition/` holds the research report and the six raw research-note files the
  chapter was written from. They are provenance, not the paper.

## Geography (three layers)
1. **GitHub = the truth.** The synced repo is the canonical state.
2. **The author's Mac + Claude Code = the workbench.** Claude Code is the
   ONLY thing that edits, commits, and pushes.
3. **This Project = the strategy room.** Its synced Files are a READ-ONLY
   window onto the repo. Sync before relying on them.

## Operating mode — read the section for your role

### If you are Claude Code (the executor)
- Plain commits: site edits, typo fixes, doc improvements. Push freely.
- Releases (git tags): substantive milestones only. A release triggers
  automatic Zenodo DOI archiving and OpenTimestamps blockchain anchoring.
  Do not create releases without the author's explicit instruction.
- NEVER modify anything in timestamps/ — those are cryptographic proofs.
- File map:
  - index.html        — the paper (GENERATED: edit editions/index.source.html + skin/edition.html, then `npm run render-edition`; never hand-edit — CI's `check-edition` gate enforces it). Self-explaining edition + avenue landscape + verification console, with the cards + console verdict BAKED to static bytes (JS-off readable).
  - editions/         — skin-free content sources: index.source.html / dossier.source.html / verify.source.html (one per edition), each with frontmatter (eyebrow/title/byline/active) + slot:body/foot/cites, plus an OPTIONAL slot:head_extra (per-edition CSS; dossier/verify use it, index omits it via the `''` fallback). Edit THESE, never the rendered *.html.
  - skin/             — the wrapper/skin (edition.html) the source renders into
  - index.md / llms.txt — GENERATED skin-free markdown projection of the source (edit the source, `npm run render-markdown`; never hand-edit — CI's `check-markdown` gate enforces it). llms.txt's chapter index is lineage-driven from lineage.json.
  - render_edition.js / verify_edition.js   — manifest-driven (EDITIONS): render index.html + dossier.html + verify.html each from its editions/*.source.html + skin/edition.html (incl. baking for index); CI `check-edition` round-trip gate covers all three.
  - bake_machinery.js — static-card baker: bakes avenue cards + console verdict into index.html (HTML twin of the md table, single-sourced from avenues.json + verify_numbers.py); called by render_edition
  - render_markdown.js / verify_markdown.js — render index.md+llms.txt from the source; CI projection gate
  - verify_projection.js — content-equivalence gate (prose + floor + machinery legs): every source prose atom AND baked avenue/console machinery present in BOTH index.html and index.md, for the working draft, every sealed chapter under chapters/<tag>/, AND every back-catalog re-skin under live/<tag>/ (vs the chapter's own sealed source + index.md) (CI `check-projection`)
  - render_backcatalog.js / verify_backcatalog.js — re-skin every lineage chapter into live/<tag>/index.html (current skin@HEAD + the chapter's OWN sealed source/avenues.json, with a banner pointing at the frozen record); CI sync gate (`check-backcatalog`). live/ is fully automated: a new chapter is born with its view in the freeze commit (`freeze-chapter.yml` runs the renderer atomically); skin/renderer changes re-skin the existing catalog (`reskin-backcatalog.yml`). Both gate before committing; humans never run it — `npm run render-backcatalog` is a local-preview convenience only.
  - live/<tag>/         — GENERATED current-skin reading view of each frozen chapter (NOT the record; chapters/<tag>/ is the immutable DOI'd record)
  - paper.html        — redirect stub → index.html (legacy link target)
  - dossier.html      — audit trail: red team, citation audit (GENERATED: edit editions/dossier.source.html + skin/edition.html, then `npm run render-edition`; never hand-edit — CI's `check-edition` gate enforces it).
  - verify.html       — independent verification: the OpenTimestamps/Bitcoin proof (GENERATED: edit editions/verify.source.html + skin/edition.html, then `npm run render-edition`; never hand-edit — CI's `check-edition` gate enforces it).
  - paper/            — optional LaTeX manuscript scaffold (on-demand legacy export; not shipped)
  - verification/     — verify script, audits, red-team report, format spec (verify_numbers.py takes an optional `--avenues <path>` override; no flag = live root, byte-unchanged). avenues.json is sealed into each frozen chapter, and the chapter's console verdict is ALSO sealed as chapters/<tag>/verdict.json (derived at freeze from the chapter's own sealed index.md, backfilled by verification/seal_verdicts.py). The back-catalog re-skin READS verdict.json — it never re-runs the verifier — so chapter-specific checks added to the global verify_numbers.py are safe: an old chapter keeps its own sealed check-set forever, never a later chapter's.
  - figures/          — vendored living-figures runtime (interactive SVG via data-figure)
  - claim_ledger.csv  — every claim, typed, with honest status
  - BOUNDARY.md       — the content/skin/machinery boundary spec (live-edition arc; the source/skin/render partition)
- Living figures (interactive SVG): authored as a `data-figure` JSON spec that
  declares a top-level `"type"`, rendered by the vendored `figures/` runtime, sealed
  into a static JS-off poster by `render-figures` (mirrors `render-math`). The core
  runtime (`figures.js` v0.2.0+) is **domain-agnostic**: new figure types register a
  poster emitter via `DossierFigures.registerPoster("type", fn)` and the sealer
  dispatches by `type` — no edit to `render_figures.js`. See `figures/README.md` for
  the reference (incl. *Adopting the engine for a new figure type*) and `AUTHORING.md`
  for the walkthrough. Two standing rules: **compose, don't reimplement** (render
  modules call the shared general primitives, never re-roll PRNG / scatter / log-zoom;
  domain primitives like Kepler live in the consuming module), and **seal after
  editing** (run `render-figures` after any `data-figure` change so the floor matches
  the source).

### If you are the strategy-room project chat (you CANNOT push)
**You CANNOT push to the repo. You decide here and hand Code paste-ready
instructions; only Claude Code (the executor) commits and pushes.** This chat
designs, drafts, audits, and plans. For any repo change, respond with an exact,
paste-ready instruction for the Claude Code tab: what to change, "show me the
diff before committing" when risky, the commit message, and "push". Deliver that instruction as ONE self-contained, copyable code block: a single fenced block holding the entire handoff — clone path, a read-the-real-HEAD-bytes step, the exact change, "show me the diff before committing", the commit message, and "push" — with no prose interleaved inside the block, so the author can copy it in a single action. All explanation, reasoning, and recommendations stay OUTSIDE the block, before it: the block is Code's to run, the surrounding prose is the author's to read. Default to that block: every handoff arrives as one copyable block unless there is something the author genuinely must read before running it — in which case keep that to a line or two ABOVE the block, and still deliver the block. Never bury the block under prose the author has to wade through to find it. Always read
the current synced repo state before proposing edits. The loop: decide here →
instruct Code → Code pushes → author hits Sync → review here.

## Upgrading this dossier
The template at github.com/m4gr4th34/open-dossier-template evolves. To pull
improvements in, use the **"Syncing template improvements" ritual** in the
template's README: machinery only (workflows, HTML/JS/CSS machinery, this
constitution file, AUTHORING.md, the format spec) — NEVER this dossier's
content (section text, terms, citation chips, verify checks, claim ledger
rows, manuscript). Always diff before committing; stop and ask on any
conflict. Because this constitution is a repo file, upgrading it is just part
of that same machinery sync — there is nothing separate to re-paste into the
Project.

## gstack
Personal, global install of [gstack](https://github.com/garrytan/gstack) (MIT,
Garry Tan) at `~/.claude/skills/gstack` — a developer toolbelt, NOT part of this
dossier's machinery or doctrine. This is a **personal install only**: team mode
is OFF, nothing was committed to this repo, and none of gstack's enforcement
(the "require gstack" CLAUDE.md block, PreToolUse gates) is active. The doctrine
above is unchanged and overrides anything a gstack skill might suggest; gstack
skills get no vote on claim labels, the ledger, or the verify gates.

**Routing note:** use **/browse** for all web browsing.

**Available skills** (`~/.claude/skills/gstack/...` for file paths):
- Inspect & ship code: `/qa`, `/qa-only`, `/review`, `/codex`, `/investigate`,
  `/ship`, `/land-and-deploy`, `/health`, `/retro`, `/learn`
- Plan & spec: `/spec`, `/autoplan`, `/office-hours`, `/plan-eng-review`,
  `/plan-devex-review`, `/plan-design-review`, `/plan-ceo-review`, `/plan-tune`,
  `/pair-agent`, `/skillify`
- Web & docs: `/browse`, `/scrape`, `/diagram`, `/make-pdf`, `/document-generate`,
  `/document-release`, `/landing-report`
- Design: `/design-consultation`, `/design-html`, `/design-review`,
  `/design-shotgun`, `/devex-review`
- iOS: `/ios-qa`, `/ios-fix`, `/ios-clean`, `/ios-sync`, `/ios-design-review`
- Context & upkeep: `/context-save`, `/context-restore`, `/freeze`, `/unfreeze`,
  `/guard`, `/careful`, `/canary`, `/cso`, `/gstack-upgrade`, `/setup-deploy`,
  `/setup-browser-cookies`, `/benchmark`, `/benchmark-models`

Run `/gstack-upgrade` to update. To later opt into team mode (which WOULD edit
this CLAUDE.md and the repo), that is a deliberate, separate decision — not done
here.

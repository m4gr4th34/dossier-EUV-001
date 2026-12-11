# What is published on aligning the mask's image at every wafer (read 2026-12-11, chain 10 run 2)

Provenance notes, not the paper. Everything here is REPORTED: search excerpts, one patent excerpt and one stored copy of a
conference paper, each read by an automated reader. No person opened a source. Ledger row U33.

## Question

Version 1.6 of the 17 nm candidate re-zeroed its image position at every wafer from one reading of a sensor on the wafer table,
carried at 0.045 nm. The eleventh referee pass showed the one published figure is 0.43 nm "after 10 wafers averaging". How often do
the makers' machines take such a reading, and how well does ONE reading repeat?

## What was found

1. Photomask Japan 2019, Proc. SPIE 11178, 111780R, doi:10.1117/12.2535900 (abstract, as indexed by the Astrophysics Data System
   and in search excerpts). A mask-to-mask overlay mismatch of 0.58 nm between a mask-registration tool and a scanner is
   attributed partly to the scanner's reticle-alignment reproducibility, "~0.43-nm after 10 wafers averaging", and the abstract
   says the 0.58 nm "is approximately 30% of the dedicated chuck overlay performance of the scanner that was used". The
   publisher's page was not retried (an earlier fetch asked for a permission nobody answered); a copy on the maker's server
   failed to load.
2. ASML patent US 9,134,625 (search excerpt): in production, alignment with a single image sensor on the table is done to save
   the time of moving a second sensor under the lens, although alignment with both is more accurate.
3. Sluijk, Castenmiller, du Croo de Jongh, Jasper, Modderman, Levasier, Loopstra, Savenije, Boonman and Cox (ASML),
   "Performance results of a new generation of 300-mm lithography systems", Proc. SPIE 4346 (2001), doi:10.1117/12.435752
   (a stored copy at fab.cba.mit.edu). The mask's image is aligned to the wafer table with the table's image sensor after the two
   tables swap, in each wafer's sequence. Its reproducibility is plotted; the values in the plot could not be read.
4. An SPIE abstract by ASML authors on the NXT:1980Di (excerpt on an author-profile page): before a wafer is exposed, the mask's
   deformation is measured during reticle alignment with the in-line alignment or image sensors.

## What was not found

- The reproducibility of one such alignment, in nanometres, for any machine.
- Any figure of the kind for an EUV machine.
- How far the alignment reference drifts between wafers or inside a lot.

## What the dossier makes of it (its own inference, labelled as such in the ledger)

- Aligning at every wafer is reported practice. The design keeps one reading per wafer.
- From item 1: that scanner's one-machine overlay is about 1.9 nm (0.58 / 0.30). If 0.43 nm averaged down as noise from single
  readings, one reading would be 1.36 nm, and two layers each aligned to 1.36 nm would differ by 1.92 nm from that alone, which
  would leave nothing for the rest of the machine. So 1.36 nm is an upper bound on one alignment, not its expected size. The
  budget does not use this: it carries the figure as published, an average over ten wafers.

## Errors found later in these notes

None yet.

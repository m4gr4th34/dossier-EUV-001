# Dose: one more reading pass (chain 10 run 5, 2026-12-11)

Provenance, not the paper. Read by an automated reader (search excerpts and three page fetches); no person opened anything.
The question: is there a published dose-control or pulse-to-pulse figure for a laser-plasma EUV source at 250 W or more,
tight enough for this design's dose budget (0.35% at three standard deviations over the 2.7 ms a point spends in the strip,
135 pulses at 50 kHz; ledger E55, G30)?

## What was read

1. **Abe, Kawasuji, Okamoto, Tanaka, Watanabe, Hori, Kodama, Shiraishi, Nakarai, Yamazaki, Okazaki, Saitou and Mizoguchi
   (Gigaphoton), "Key components technology update of 100W EUV light source for HVM", poster P-PA-06, International
   Symposium on EUVL, Maastricht, 5 October 2015** (euvlsymposium.lbl.gov/pdf/2015/Posters/P-PA-06_Abe.pdf; fetched).
   Prototype 2 at 35 kHz under closed-loop control: dose-controlled power 49 to 87 W over 1.8 billion pulses, "Dose error
   3 sigma: <0.2%", dose overhead 30 to 55% (target 20%). Prototype 1 at 20 kHz: 10 W, under 0.2%, overhead 25%.
   NOT STATED: how the dose error is defined (the window in pulses or milliseconds, slit or die). No pulse-to-pulse figure
   (two labels, "30%" and "25%", sit beside "typical pulse to pulse data" without saying what they measure).
2. **Fomenkov (ASML), "EUV Source for Lithography in HVM: performance and prospects", Source Workshop, Amsterdam,
   5 November 2019** (euvlitho.com/2019/S1.pdf; fetched again, a stored copy). Slide 22: 250 W "with 99.90% fields
   meeting dose spec"; slide 21: "250W EUV power meeting dose stability requirements"; slide 64: "Dose Margin 10%" at
   250 W, 50 kHz; slide 65: histograms of pulse energy at 450 and 500 W in burst at 80 kHz, no figure. The VALUE of the
   dose specification, its window and any pulse-to-pulse figure are stated nowhere in the slides.
3. **Search excerpts only (not opened, identity incomplete, NOT USED in any figure):** an author page on the SPIE Digital
   Library quoting Gigaphoton abstracts ("an inband power of 270W under dose-controlled operation", a dose error "improved
   ... by 50%", no absolute figure); a Komatsu technical report quoted by the search engine as showing 113 W in burst at a
   95% duty for 134 hours with a three-sigma figure under 0.5% - its page returned "not found" when fetched.
4. Fomenkov et al., Proc. SPIE 10809, 108091L (2018), doi:10.1117/12.2502801 ("NXE:3400B EUV source performance in the
   field..."): abstract only, no dose figure in it.

## What it gives

- The tightest published closed-loop dose figure is still 0.2% at three standard deviations, at 40 W (Cymer 2013, on
  file as U30) and now also at 49 to 87 W (Gigaphoton 2015), each with a quarter to a half of the power held back, and
  each without a stated window.
- At 250 W the maker says fields meet "dose spec" and does not say what the specification is; its 2017 paper (U20)
  gives the target as under 0.5%.
- No pulse-to-pulse figure of either maker's source was found.

So: nothing read puts a source of 250 W or more at 0.35% over 2.7 ms. Dose stays OPEN with its number. What would close
it: the source maker's figure at 370 to 415 W over that window; or a higher pulse rate (67 kHz would do it at the assumed
1.5% a pulse, which is itself unsourced); or a slower scan, which costs wafers an hour.

## Not retried
The SPIE page of doi 10.1117/12.2535900 (asked for a permission in an earlier run; left alone).

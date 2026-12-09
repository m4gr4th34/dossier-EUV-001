#!/usr/bin/env python3
"""Stage 3, bookkeeping: where the in-band light is absorbed (criterion A11, first step).

Not a thermal model. It follows 250 W of in-band light from the doorway through
four illuminator mirrors, the mask and six projection mirrors, and books what
each absorbs. Two counts bracket the truth, because a factor of 1.4-3 of the
light is lost at a place this dossier cannot identify (ledger G4):
  FORWARD  from the doorway: every loss is at a listed reflection (the missing
           light is lost at the very end) - an upper bound on each element;
  BACKWARD from the wafer:   the wafer power is right and every listed
           reflection is right (the missing light is lost before the first
           mirror) - a lower bound on each element.
Out-of-band and infrared light, which also heat the first mirrors, are not
counted. Mask: a clear mask reflects 65%; a mask half covered by absorber is
taken to send half as much on."""
names = ["illuminator 1 (field facets)", "illuminator 2 (pupil facets)", "illuminator 3", "illuminator 4", "MASK", "projection 1", "projection 2", "projection 3", "projection 4", "projection 5", "projection 6"]
def forward(P0, R, cover):
    P = P0; out = []
    for n in names:
        r = 0.65 * (1 - cover) if n == "MASK" else R
        out.append((n, P, P * (1 - r))); P *= r
    return out, P
def backward(Pw, R, cover):
    P = Pw; out = []
    for n in reversed(names):
        r = 0.65 * (1 - cover) if n == "MASK" else R
        Pin = P / r; out.append((n, Pin, Pin - P)); P = Pin
    return list(reversed(out)), P
if __name__ == "__main__":
    # Dose is defined in the bright parts of the image, so the wafer power implied by the throughputs (1.2-1.6 W) is
    # for a CLEAR mask. Light up to the mask does not depend on the pattern; a half-covered mask absorbs more and sends
    # half as much on to the projection mirrors and the wafer.
    fa, wa = forward(250.0, 0.67, 0.0); fb, wb = forward(250.0, 0.70, 0.0)
    ba, ia = backward(1.2, 0.70, 0.0); bb, ib = backward(1.6, 0.67, 0.0)
    print("check: the forward count books %.6f W of the 250 W (absorbed + delivered)" % (sum(a for _, _, a in fb) + wb))
    print("%-30s absorbed, W, clear mask: backward (lower)   forward (upper)   | mask half covered: backward   forward" % "")
    for (n, pin1, a1), (_, pin2, a2), (_, pin3, a3), (_, pin4, a4) in zip(ba, bb, fa, fb):
        lo_b, hi_b, lo_f, hi_f = min(a1, a2), max(a1, a2), min(a3, a4), max(a3, a4)
        if n == "MASK": h = [x * (1 - 0.325) for x in (min(pin1, pin2), max(pin1, pin2), min(pin3, pin4), max(pin3, pin4))]
        elif n.startswith("projection"): h = [0.5 * x for x in (lo_b, hi_b, lo_f, hi_f)]
        else: h = [lo_b, hi_b, lo_f, hi_f]
        print("%-30s                  %5.1f - %-5.1f        %5.1f - %-5.1f   |          %5.1f - %-5.1f  %5.1f - %-5.1f" % (n, lo_b, hi_b, lo_f, hi_f, h[0], h[1], h[2], h[3]))
    print("delivered to the wafer (clear mask): forward %.2f-%.2f W against 1.2-1.6 W implied by the throughputs; the backward count needs only %.0f-%.0f W at the doorway" % (wa, wb, ia, ib))
    # Fourth referee pass: the brackets above are bounds only for an element on which the missing light is NOT lost.
    lo, hi = wa / 1.6, wb / 1.2
    print("the missing light is a factor of %.2f-%.2f; if it were all lost on the first illuminator mirror (for example in gaps between facets), that mirror would absorb %.0f-%.0f W" % (lo, hi, 250 - 250 * 0.70 / lo, 250 - 250 * 0.67 / hi))


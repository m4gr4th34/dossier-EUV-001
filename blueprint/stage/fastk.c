/* Chapter 2, chain 10 run 3: the sample loop of stage/flex.py's run(), step for step, in C.
   Nothing is decided here: the plant, the controller sections, the gain, the reference and feedforward series and the
   noise draws are all computed by flex.py's own code (see fast17.py) and passed in. Position-dependent force is the one
   line budget/rows17.py adds (ripple = 0 gives flex.py's line). Compile without contraction so that sums are those of the
   Python source: gcc -O2 -ffp-contract=off -shared -fPIC fastk.c -o fastk.so -lm */
#include <math.h>
int stage_run(int n, int ns, const double *Ad, const double *Bd, const double *Cp, double Kp,
              int nsec, const double *bn, const double *an, const int *ord,
              const double *a, const double *amid, const double *aend, const double *Fff,
              const double *z, double sens, double fdist, double T,
              double rip, double pitch, double phase, double *err)
{
    double xp[4] = {0, 0, 0, 0}, xn[4], st[8][3], Fprev = 0.0, xr = 0.0, vr = 0.0;
    const double twopi = 2 * 3.141592653589793;
    int i, q, r, c;
    for (q = 0; q < 8; q++) for (r = 0; r < 3; r++) st[q][r] = 0.0;
    for (i = 0; i < n; i++) {
        double y = 0.0, e, u, F, Fa;
        for (c = 0; c < ns; c++) y += Cp[c] * xp[c];
        e = xr - y; err[i] = e;
        if (fabs(e) > 1e-3) return 0;
        u = Kp * (e + sens * z[2 * i]);
        for (q = 0; q < nsec; q++) {
            const double *b = bn + 3 * q, *aa = an + 3 * q; int o = ord[q];
            double y2 = b[0] * u + st[q][0];
            for (r = 0; r < o - 1; r++) st[q][r] = b[r + 1] * u - aa[r + 1] * y2 + st[q][r + 1];
            st[q][o - 1] = b[o] * u - aa[o] * y2; u = y2;
        }
        F = u + Fff[i];
        Fa = Fprev * (1.0 + rip * sin(twopi * y / pitch + twopi * phase)) + fdist * z[2 * i + 1]; Fprev = F;
        for (r = 0; r < ns; r++) { double s = 0.0; for (c = 0; c < ns; c++) s += Ad[r * ns + c] * xp[c]; xn[r] = s + Bd[r] * Fa; }
        for (r = 0; r < ns; r++) xp[r] = xn[r];
        xr += vr * T + T * T * (a[i] + 2 * amid[i]) / 6; vr += T * (a[i] + 4 * amid[i] + aend[i]) / 6;
    }
    return 1;
}

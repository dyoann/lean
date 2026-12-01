"""Échantillonnage aléatoire de triplets de premiers consécutifs (p, q, r) à très grande échelle.

Pour chaque ordre de grandeur 10^k, on tire des points x au hasard dans [10^k, 2*10^k]
et on prend p = premier suivant x, puis q et r. On teste :
  (B) r - q > q - p   (l'écart augmente)
  (A) q^2 < p*r
Un contre-exemple à A063535 serait un triplet avec B vrai et A faux.
Il exige g1^2 > 2p (g1 = q - p) ; on affiche donc le plus grand rapport g1^2/(2p) observé
(il faudrait > 1).

Les premiers sont des premiers « probables » (test de gmpy2), ce qui suffit pour explorer.
Usage : python3 tools/a063535_random.py
"""
import math
import random
import time

import gmpy2

PLAN = [(20, 5000), (30, 5000), (50, 3000), (100, 2000), (200, 500), (300, 200), (1000, 20)]


def run(k, n, rng):
    lo = 10 ** k
    mismatches = 0
    increasing = 0
    max_g = 0
    best_log_ratio = -math.inf
    for _ in range(n):
        x = rng.randrange(lo, 2 * lo)
        p = gmpy2.next_prime(x)
        q = gmpy2.next_prime(p)
        r = gmpy2.next_prime(q)
        g1, g2 = int(q - p), int(r - q)
        b = g2 > g1
        a = q * q < p * r
        increasing += b
        if a != b:
            mismatches += 1
        max_g = max(max_g, g1, g2)
        log_ratio = 2 * math.log10(g1) - math.log10(2) - math.log10(int(p))
        best_log_ratio = max(best_log_ratio, log_ratio)
    return increasing, mismatches, max_g, best_log_ratio


def main():
    rng = random.Random(20261201)
    print(f"{'ordre':>8} {'triplets':>9} {'écart croissant':>16} {'contre-ex.':>10} "
          f"{'plus grand écart vu':>20} {'écart nécessaire ≈ √(2p)':>26} {'max g1²/(2p)':>14} {'durée':>7}")
    for k, n in PLAN:
        t = time.time()
        inc, mis, max_g, lr = run(k, n, rng)
        need = "1.41e+%d" % (k // 2) if k % 2 == 0 else "4.47e+%d" % (k // 2)  # √(2·10^k)
        print(f"{'1e'+str(k):>8} {n:>9} {inc:>16} {mis:>10} {max_g:>20} {need:>26} {'1e%.1f' % lr:>14} "
              f"{time.time()-t:>6.1f}s", flush=True)


if __name__ == "__main__":
    main()

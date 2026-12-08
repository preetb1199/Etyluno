# Etyluno (`etyluno-eval` v0.1.0) — Statistical Foundations

1. **Fixed-Population Net Reduction:** $R_{\text{pop}} = 1 - H_{\text{pop}} / H_{\text{before}}$, where $H_{\text{pop}} = (1 - a) H_{\text{ans}}$ and $\mathrm{Correct}_{\text{pop}} = (1 - a)(1 - H_{\text{ans}})$.
2. **Exact Two-Sided Binomial McNemar Test:** For $b$ Wrong-to-Correct fixes and $c$ Correct-to-Wrong regressions ($n = b + c$, $k = \min(b, c)$):
   $$p = \min\!\left(1,\; 2\sum_{i=0}^{k} \binom{n}{i} 2^{-n}\right).$$
3. **Wilson Score Interval:** Avoids the severe under-coverage of naive Wald intervals at small hallucination rates ($p \in [0.01, 0.15]$) while clipping cleanly to exact `0.0` at $k=0$ and `1.0` at $k=n$.

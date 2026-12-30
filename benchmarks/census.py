"""Print census tables for arXiv:2612.45490 abstract numbers."""
from fractions import Fraction

from finfield_lab import (
    QS_D2, EXACT_128, MEAN_ACC_128, label_fraction, exact_rate,
    nonexact_mean_error, cp_lower_all_success, screening_candidates,
    budget_scale_toy, domain_size,
)

print("== d=2: 1,024 labels as share of full domain ==")
for q in QS_D2:
    f = label_fraction(q, 2, 1024)
    print(f"q={q:4d} domain={domain_size(q,2):7d} share={float(f)*100:6.3f}% "
          f"screening={screening_candidates(q,2)}")

print("\n== 128 labels: mean accuracy vs exactness ==")
print(f"mean acc {float(MEAN_ACC_128)*100:.2f}%  exact {EXACT_128[0]}/{EXACT_128[1]}"
      f" = {float(exact_rate(EXACT_128))*100:.3f}%")
print(f"avg error per non-exact (toy): "
      f"{float(nonexact_mean_error(MEAN_ACC_128, EXACT_128)):.3f} pp")

print("\n== 1,024 labels: 128/128 exact ==")
print(f"one-sided 95% CP lower bound: {cp_lower_all_success(128)*100:.2f}%"
      f"  (certified theory bound: >97.1%)")

print("\n== q=5, d=8 ==")
print(f"domain {domain_size(5,8)}, 2,000 labels = "
      f"{float(label_fraction(5,8,2000))*100:.3f}% of domain, "
      f"screening candidates {screening_candidates(5,8)}")

print("\n== budget scale toy (natural log, constants unspecified) ==")
for q in QS_D2:
    s = budget_scale_toy(q, 2, 0.5)
    print(f"q={q:4d} scale~{s:8.1f}  domain/scale ~{domain_size(q,2)/s:7.1f}x")

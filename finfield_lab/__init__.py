"""Exact-arithmetic checks of arXiv:2612.45490 abstract numbers.

Only the abstract was read; the original experiments are not reproduced.
Toy models are labelled as toys.
"""
from fractions import Fraction
import math

# --- Abstract constants (arXiv:2612.45490, submitted 28 Dec 2026) ---
WIDTHS = (5, 5, 3)                 # hidden widths of the embedded classifier
N_TASKS = 6                        # synthetic tasks over prime fields
QS_D2 = (127, 251, 257, 509)       # primes tested at d=2
CERTIFIED_LB_1024 = Fraction(971, 1000)   # joint success > 97.1% at 1,024 labels
MEAN_ACC_128 = Fraction(9941, 10000)       # mean XOR test accuracy 99.41%
EXACT_128 = (79, 128)              # exact classifiers at 128 labels
EXACT_1024 = (128, 128)            # exact classifiers at 1,024 labels
ALIGN_GAIN_PP = Fraction(2071, 100)        # +20.71 percentage points
Q5D8_LABELS = 2000
Q5D8_MAPS_PER_TASK = 16
READOUT_L1 = Fraction(7707, 10000)         # 77.07% full-domain limit
READOUT_L2 = Fraction(7266, 10000)         # 72.66% full-domain limit


def domain_size(q, d):
    return q ** d


def label_fraction(q, d, labels):
    """Fraction of the full domain covered by `labels` labelled points."""
    return Fraction(labels, domain_size(q, d))


def exact_rate(pair):
    return Fraction(pair[0], pair[1])


def nonexact_mean_error(mean_acc, exact_pair):
    """Toy: if mean accuracy is over the same classifiers, the average
    error carried by each non-exact classifier. Abstract says 'test'
    accuracy vs exactness on the full domain, so this is an upper-bound
    style toy, not a reported number."""
    total_err_pp = exact_pair[1] * (1 - mean_acc) * 100
    return total_err_pp / (exact_pair[1] - exact_pair[0])


def cp_lower_all_success(n, alpha=0.05):
    """One-sided Clopper-Pearson lower bound when all n trials succeed."""
    return alpha ** (1.0 / n)


def screening_candidates(q, d):
    """Exhaustive screening examines (q^d - 1)/2 candidates."""
    return (domain_size(q, d) - 1) // 2


def budget_scale_toy(q, d, delta):
    """Toy scale of d*log q + q*log(1/delta) with natural logs.
    The abstract states an order bound: log base and constants are
    unspecified, so this is a scale, not a label count."""
    return d * math.log(q) + q * math.log(1.0 / delta)


def align_baseline_ceiling():
    """A +20.71pp gain implies the unaligned baseline was at most this."""
    return 100 - ALIGN_GAIN_PP


def readout_gap():
    return (READOUT_L1 - READOUT_L2) * 100  # percentage points

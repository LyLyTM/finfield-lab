import unittest
from fractions import Fraction

from finfield_lab import (
    WIDTHS, QS_D2, EXACT_128, EXACT_1024, MEAN_ACC_128,
    READOUT_L1, READOUT_L2, domain_size, label_fraction, exact_rate,
    nonexact_mean_error, cp_lower_all_success, screening_candidates,
    budget_scale_toy, align_baseline_ceiling, readout_gap,
)


class TestFinfield(unittest.TestCase):
    def test_widths(self):
        self.assertEqual(sum(WIDTHS), 13)

    def test_exact_rate_128(self):
        self.assertEqual(exact_rate(EXACT_128), Fraction(79, 128))
        self.assertAlmostEqual(float(exact_rate(EXACT_128)) * 100, 61.71875)

    def test_nonexact_carry_all_error(self):
        # 49 non-exact classifiers share 128 * 0.59 = 75.52 pp of error
        self.assertEqual(nonexact_mean_error(MEAN_ACC_128, EXACT_128),
                         Fraction(1888, 1225))

    def test_all_exact_cp_bound(self):
        # 128/128 exact -> one-sided 95% CP lower bound ~97.69%,
        # above the certified 97.1% theoretical bound
        self.assertAlmostEqual(cp_lower_all_success(128), 0.97687, places=4)
        self.assertGreater(cp_lower_all_success(128), 0.971)

    def test_label_fraction_shrinks_with_q(self):
        fr = [label_fraction(q, 2, 1024) for q in QS_D2]
        self.assertEqual(fr[0], Fraction(1024, 16129))   # q=127: ~6.35%
        self.assertEqual(fr[-1], Fraction(1024, 259081))  # q=509: ~0.40%
        self.assertTrue(all(a > b for a, b in zip(fr, fr[1:])))

    def test_q5d8_domain(self):
        self.assertEqual(domain_size(5, 8), 390625)
        self.assertEqual(label_fraction(5, 8, 2000), Fraction(16, 3125))

    def test_screening(self):
        self.assertEqual(screening_candidates(5, 8), 195312)
        self.assertEqual(screening_candidates(509, 2), 129540)
        self.assertEqual(screening_candidates(127, 2), 8064)

    def test_align_ceiling(self):
        self.assertEqual(align_baseline_ceiling(), Fraction(7929, 100))

    def test_readout_gap(self):
        self.assertEqual(readout_gap(), Fraction(441, 100))
        self.assertEqual(1 - READOUT_L1, Fraction(2293, 10000))
        self.assertEqual(1 - READOUT_L2, Fraction(2734, 10000))

    def test_budget_scale_far_below_domain(self):
        # toy natural-log scale at q=127, d=2, delta=1/2 is ~98,
        # ~165x below the full domain 16,129 (constants unspecified)
        scale = budget_scale_toy(127, 2, 0.5)
        self.assertAlmostEqual(scale, 97.72, places=2)
        self.assertGreater(domain_size(127, 2) / scale, 160)


if __name__ == "__main__":
    unittest.main()

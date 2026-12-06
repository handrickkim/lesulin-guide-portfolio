"""Consistency check of the figures published in README/docs.

Recomputes precision/recall/F1 from the published confusion matrices and
checks the derived ratios. It does NOT re-run any classifier and uses no raw data.
"""
import unittest

CM = {"Rules": (40, 7, 2, 41), "LLM-only": (34, 1, 8, 47), "Hybrid": (39, 3, 3, 45)}
PUBLISHED = {"Rules": (85.1, 95.2, 89.9), "LLM-only": (97.1, 81.0, 88.3), "Hybrid": (92.9, 92.9, 92.9)}


def prf(tp, fp, fn):
    p, r = tp / (tp + fp), tp / (tp + fn)
    return p, r, 2 * p * r / (p + r)


class TestPublishedFigures(unittest.TestCase):
    def test_each_matrix_covers_90(self):
        for name, cm in CM.items():
            self.assertEqual(sum(cm), 90, name)

    def test_same_ground_truth(self):
        # same human labels -> identical positive/negative totals across methods
        self.assertEqual({tp + fn for tp, _, fn, _ in CM.values()}, {42})
        self.assertEqual({fp + tn for _, fp, _, tn in CM.values()}, {48})

    def test_prf_match_published(self):
        for name, (tp, fp, fn, _) in CM.items():
            got = [round(100 * x, 1) for x in prf(tp, fp, fn)]
            self.assertEqual(got, list(PUBLISHED[name]), name)

    def test_strata_and_savings(self):
        self.assertEqual(47 + 43, 90)
        self.assertEqual(CM["Rules"][0] + CM["Rules"][1], 47)  # rule-positive stratum
        self.assertAlmostEqual(1 - 18 / 90, 0.80)               # LLM calls
        self.assertAlmostEqual(round(1 - 0.12 / 0.56, 2), 0.79)  # API cost


if __name__ == "__main__":
    unittest.main()

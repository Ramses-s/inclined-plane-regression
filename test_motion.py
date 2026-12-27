import unittest
from motion import np, sample, sweep, fit, update_weights_biases


class TestMotion(unittest.TestCase):
    def test_exact_motion(self):
        x = np.arange(10.)
        row = fit(x, 100 + 20*x + 50*x**2)
        np.testing.assert_allclose(row[:3], [50, 20, 100])

    def test_update(self):
        x = np.array([1., 2.])
        row = update_weights_biases(x, np.zeros(2), 1, 2, 3, 1, 3, -1)
        np.testing.assert_allclose(row[3], [9, 20])

    def test_sweep(self):
        x, y = sample()
        rows = sweep(x, y)
        self.assertEqual(len(rows), 120)
        self.assertTrue(all(r[1:3] == [2780, 50] for r in rows))
        self.assertLessEqual(fit(x, y)[-1], min(r[-1] for r in rows))

    def test_repeated_time(self):
        with self.assertRaises(ValueError):
            fit(np.ones(5), np.arange(5.))

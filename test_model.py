import unittest
import numpy as np
from scipy.integrate import solve_ivp
from model import generator, simulate, example


class TestModel(unittest.TestCase):
    def test_mass_conservation(self):
        rates = {(0, 1): .6, (1, 0): .2, (1, 2): .1}
        a = generator(rates, [0]*4)
        result = simulate(a, [1, 0, 0, 0], [0, 1, 10])
        np.testing.assert_allclose(result.sum(axis=1), 1)
        self.assertTrue((result >= -1e-12).all())

    def test_independent_elimination(self):
        result = simulate(generator({}, [.5, 0, 0, 0]), [1, 0, 0, 0], [0, 2])
        np.testing.assert_allclose(result[:, 0], [1, np.exp(-1)])

    def test_example_decay(self):
        _, result = example()
        self.assertTrue((np.diff(result.sum(axis=1)) <= 1e-12).all())

    def test_irregular_grid_against_independent_numerical_solver(self):
        rates = {(0, 1): .22, (1, 2): .12, (2, 0): .09, (3, 1): .17}
        matrix = generator(rates, [.01, .03, .02, .04])
        initial = np.array([1., .1, 0., .2])
        times = np.array([0., .1, .37, 1.8, 7.25, 11.3])
        reference = solve_ivp(lambda _, x: matrix @ x, (times[0], times[-1]),
                              initial, t_eval=times, method="DOP853",
                              rtol=1e-11, atol=1e-13)
        self.assertTrue(reference.success, reference.message)
        np.testing.assert_allclose(simulate(matrix, initial, times), reference.y.T,
                                   rtol=1e-9, atol=1e-11)
        np.testing.assert_allclose(matrix.sum(axis=0), [-.01, -.03, -.02, -.04])

    def test_invalid_rate(self):
        with self.assertRaises(ValueError):
            generator({(0, 1): -1}, [0]*4)


if __name__ == "__main__":
    unittest.main()

"""Quadratic motion with Gaussian position noise. Units: cm and s."""
import numpy as np


def sample(seed=3, size=1000):
    rng = np.random.RandomState(seed)
    t = rng.random_sample(size) * 100
    return t, 100 + 20*t + 100*t**2/2 + rng.normal(0, 20000, size)


def update_weights_biases(x, y, w1, w0, bias, delta_w1, delta_w0, delta_bias):
    w1 += delta_w1
    w0 += delta_w0
    bias += delta_bias
    prediction = w1*x**2 + w0*x + bias
    mse = np.mean((y - prediction)**2)
    return [w1, w0, bias, prediction, mse]


def sweep(x, y):
    params = [300., 2780., 50.]
    update_outputs = []
    for _ in range(120):
        row = update_weights_biases(x, y, *params, -2.5, 0., 0.)
        update_outputs.append(row)
        params = row[:3]
    return update_outputs


def fit(x, y):
    design = np.column_stack((x**2, x, np.ones_like(x)))
    coef, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    if rank < 3:
        raise ValueError("At least three distinct times are required.")
    return update_weights_biases(x, y, *coef, 0., 0., 0.)


if __name__ == "__main__":
    t, y = sample()
    best = min(sweep(t, y), key=lambda row: row[-1])
    for label, row in [('Sweep', best), ('Least squares', fit(t, y))]:
        print(f'{label}: a = {2*row[0]:.3f} cm/s² | RMSE = {np.sqrt(row[-1]):.2f} cm')

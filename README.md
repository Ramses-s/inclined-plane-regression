# Estimating acceleration on an inclined plane

**English** · [Español](README.es.md)

How much does the assumed initial velocity affect the acceleration estimate? Two fits use the same 1,000 simulated positions of a cart accelerating at 100 cm/s².

![Two quadratic fits on the same simulated sample](fit.png)

| Fit | Acceleration (cm/s²) | RMSE (cm) |
|---|---:|---:|
| Fixed initial velocity and intercept | 30.00 | 45,637.13 |
| Joint least squares | 98.98 | 20,323.74 |

The first fit compensates for an excessive initial speed by reducing curvature. Estimating all three parameters brings the relative acceleration error down to 1.02%. The initial position remains difficult to recover at this noise level.

[Analysis and equations](quadratic_motion.ipynb) · [Source](motion.py) · [Tests](test_motion.py)

## Background and local setup

The original assignment was due February 17, 2023. The portfolio edition fixes parameter updates, completes the 120-step sweep and adds the least-squares comparison. The plot uses a new simulation with seed 3.

```bash
python -m pip install -r requirements.txt notebook
python motion.py
python -m unittest -v
jupyter notebook quadratic_motion.ipynb
```

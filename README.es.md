# Estimación de la aceleración en un plano inclinado

[English](README.md) · **Español**

¿Qué tanto influye la velocidad inicial en el cálculo de la aceleración? Para probarlo, comparé dos ajustes sobre las mismas 1 000 posiciones simuladas de un carrito con aceleración de 100 cm/s².

![Comparación de las curvas sobre la misma muestra simulada](fit.png)

| Ajuste | Aceleración (cm/s²) | RMSE (cm) |
|---|---:|---:|
| Barrido con velocidad e intercepto fijos | 30.00 | 45 637.13 |
| Mínimos cuadrados con tres parámetros libres | 98.98 | 20 323.74 |

La primera curva compensa una velocidad inicial demasiado alta reduciendo la curvatura. Al estimar los tres parámetros juntos, el error relativo en la aceleración baja al 1.02 %. La posición inicial sigue siendo difícil de recuperar con este nivel de ruido.

[Análisis y ecuaciones](quadratic_motion.ipynb) · [Código](motion.py) · [Pruebas](test_motion.py)

## Origen y ejecución

La tarea original tenía como fecha de entrega el 17 de febrero de 2023. La versión de portafolio corrige las actualizaciones, completa el barrido de 120 pasos y añade la comparación por mínimos cuadrados. La gráfica corresponde a la nueva simulación con semilla 3.

```bash
python -m pip install -r requirements.txt notebook
python motion.py
python -m unittest -v
jupyter notebook quadratic_motion.ipynb
```

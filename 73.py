from numpy import sin

from scipy.integrate import quad

def f(x):
    return sin(x**2)

resultado, error = quad(f, 0, 2)

print(f"La integral definida de sin(x^2) en el intervalo [0, 2] es: {resultado:.5f}")
print(f"Estimación del error: {error:.2e}")

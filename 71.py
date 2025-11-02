import sympy as sp

x = sp.Symbol('x')
x_deriv = sp.Function('x')(sp.Symbol('t')) 

ecuacion1 = x**2 - 5*x + 7
solucion1 = sp.solve(ecuacion1, x)
print("1. Solución de x^2 - 5x + 7 = 0:")
sp.pprint(solucion1)

ecuacion2 = 7*x**2 + 9*x - 7 - (8*x**2 - 2*x - 3)

ecuacion2 = sp.simplify(ecuacion2)
solucion2 = sp.solve(ecuacion2, x)
print("\n2. Solución de 7x^2 + 9x - 7 = 8x^2 - 2x - 3:")
sp.pprint(solucion2)

import sympy as sp
import matplotlib.pyplot as plt
import numpy as np
print('''SP es la abreviación por la cuál se conoce a la librería SYMPY
PLT es la abreviación por la cuál se conoce a la librería PYPLOT
NP es la abreviación por la cuál se conoce a la librería NUMPY''')
print("En este código vamos a comprobar que la función matemática 'f(x)' NO es continua en x=1")

# Declaro a "X" como una variable
x = sp.symbols('x')

# Definimos la función Matemática a analizar
f = 1/(x-1)

# Definimos los límites de la función cuando "x" tiende a 1
lim_left = sp.limit(f,x,1,dir='-')
lim_right = sp.limit(f,x,1,dir='+')

# Analizamos la continuidad de la función
print(f"Límite de f(x) cuando X tiende a 1 por izquierda: {lim_left}")
print(f"Límite de f(x) cuando X tiende a 1 por derecha: {lim_right}")

# Definimos los puntos para los cuales valuaremos la función "f(x)" ó "f"
x_vals = np.linspace(0,2,400)
y_vals = [1/(val-1) if val != 1 else None for val in x_vals]

# Defino el gráfico para ver cómo se comporta la función "f(x)" ó "f"
plt.figure(figsize=(10,6))
plt.plot(x_vals,y_vals,label=r'$f(x)=\frac{1}{x-1}$')
plt.axvline(x=1,color='r',linestyle='--',label='x=1')
plt.ylim(-10,10)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Visualización de la discontinuidad en x=1')
plt.legend()
plt.grid(True)
plt.show()
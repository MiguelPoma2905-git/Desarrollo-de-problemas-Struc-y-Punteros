import random

# Clase que representa una neurona simple
class Neurona:
    def __init__(self, pesos):
        self.pesos = pesos
    
    def activar(self, entradas):
        # Producto punto entradas·pesos
        return sum(e*w for e, w in zip(entradas, self.pesos))

# Definimos una red neuronal muy básica
class RedNeuronal:
    def __init__(self):
        # Capa oculta con 2 neuronas
        self.capa_oculta = [Neurona([0.5, -0.2]), Neurona([-0.3, 0.8])]
        # Capa de salida con 1 neurona
        self.capa_salida = [Neurona([0.7, 0.6])]
    
    def predecir(self, entrada):
        # Paso por capa oculta
        salida_oculta = [n.activar(entrada) for n in self.capa_oculta]
        # Paso por capa de salida
        salida_final = [n.activar(salida_oculta) for n in self.capa_salida]
        return salida_final[0]

# Simulación de características de imágenes
# (en la práctica serían pixeles, aquí solo números aleatorios)
imagen_cat = [random.random(), random.random()]
imagen_dog = [random.random(), random.random()]

# Creamos la red
red = RedNeuronal()

# Predicciones
pred_cat = red.predecir(imagen_cat)
pred_dog = red.predecir(imagen_dog)

# Interpretación simple: si el valor es positivo → CAT, si es negativo → DOG
print("Entrada CAT:", imagen_cat, "→ Predicción:", "CAT" if pred_cat > 0 else "DOG")
print("Entrada DOG:", imagen_dog, "→ Predicción:", "CAT" if pred_dog > 0 else "DOG")

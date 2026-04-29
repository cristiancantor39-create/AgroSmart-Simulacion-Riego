import random
import matplotlib.pyplot as plt


# CONFIGURACIÓN

dias = 60
humedad_trad = []
humedad_int = []
humedad_adapt = []

agua_trad = 0
agua_int = 0
agua_adapt = 0

h_trad = 60
h_int = 60
h_adapt = 60

umbral_basico = 50
umbral_adapt = 50

# SIMULACIÓN

for dia in range(dias):

    # Temperatura diaria influye en evaporación
    temperatura = random.uniform(20, 35)
    evaporacion = temperatura * 0.15

    # 20% probabilidad de lluvia
    lluvia = random.choices([0, 12], weights=[80, 20])[0]

    # ---------------- SISTEMA TRADICIONAL ----------------
    if dia % 3 == 0:
        h_trad += 15
        agua_trad += 15

    h_trad = h_trad - evaporacion + lluvia
    h_trad = max(0, min(100, h_trad))
    humedad_trad.append(h_trad)

    # ---------------- SISTEMA INTELIGENTE BÁSICO ----------------
    if h_int < umbral_basico and lluvia == 0:
        h_int += 15
        agua_int += 15

    h_int = h_int - evaporacion + lluvia
    h_int = max(0, min(100, h_int))
    humedad_int.append(h_int)

    # ---------------- SISTEMA INTELIGENTE ADAPTATIVO ----------------
    promedio = sum(humedad_adapt)/len(humedad_adapt) if humedad_adapt else 60

    if promedio < 55:
        umbral_adapt = 55
    elif promedio > 70:
        umbral_adapt = 45
    else:
        umbral_adapt = 50

    if h_adapt < umbral_adapt and lluvia == 0:
        h_adapt += 15
        agua_adapt += 15

    h_adapt = h_adapt - evaporacion + lluvia
    h_adapt = max(0, min(100, h_adapt))
    humedad_adapt.append(h_adapt)


# RESULTADOS NUMÉRICOS

ahorro_basico = ((agua_trad - agua_int) / agua_trad) * 100
ahorro_adapt = ((agua_trad - agua_adapt) / agua_trad) * 100

print("Consumo agua tradicional:", agua_trad)
print("Consumo agua inteligente básico:", agua_int)
print("Consumo agua inteligente adaptativo:", agua_adapt)
print("Ahorro sistema básico: {:.2f}%".format(ahorro_basico))
print("Ahorro sistema adaptativo: {:.2f}%".format(ahorro_adapt))


# GRÁFICA HUMEDAD

plt.figure(figsize=(12,5))
plt.plot(humedad_trad, linewidth=2)
plt.plot(humedad_int, linewidth=2)
plt.plot(humedad_adapt, linewidth=2)
plt.grid(True)
plt.xlabel("Días")
plt.ylabel("Humedad del suelo (%)")
plt.title("Comparación de Sistemas de Riego - AgroSmart")
plt.legend(["Tradicional", "Inteligente Básico", "Inteligente Adaptativo"])
plt.show()


# GRÁFICA CONSUMO DE AGUA

plt.figure(figsize=(8,5))
plt.bar(["Tradicional", "Inteligente Básico", "Inteligente Adaptativo"],
        [agua_trad, agua_int, agua_adapt])
plt.ylabel("Consumo total de agua")
plt.title("Comparación de Consumo Hídrico")
plt.show()
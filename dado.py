import random

def simularLanzamientoDado(numeroDeLanzamientos):
    # Inicializar contadores para cada cara del dado (1 al 6)
    resultados = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0}

    # Simulación de los lanzamientos
    for i in range(numeroDeLanzamientos):
        tiro = random.randint(1, 6)
        resultados[tiro] += 1

    # Mostrar resultados
    print("\nResultados:")
    for cara, veces in resultados.items():
        porcentaje = (veces / numeroDeLanzamientos) * 100
        print(f"Cara {cara}: {veces} veces ({porcentaje:.2f}%)")

if __name__ == "__main__":
    lanzamientos = int(input("¿Cuántas veces quieres lanzar el dado? "))
    simularLanzamientoDado(lanzamientos)
# Simulación de lanzamientos de un dado de seis caras
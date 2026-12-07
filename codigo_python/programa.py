import random

PALABRAS = {
    "1": ("Tecnología", ["PYTHON", "ALGORITMO", "VARIABLE", "INTERNET", "SERVIDOR"]),
    "2": ("Países", ["ECUADOR", "COLOMBIA", "ARGENTINA", "ESPANA", "MEXICO"]),
    "3": ("Animales", ["TORTUGA", "ELEFANTE", "DELFIN", "JAGUAR", "CONDOR"])
}


def elegir_palabra():
    print("\nCategorías: 1. Tecnología | 2. Países | 3. Animales")
    opcion = input("Elige 1, 2 o 3: ").strip()
    while opcion not in PALABRAS:
        opcion = input("Opción inválida. Elige 1, 2 o 3: ").strip()
    categoria, lista = PALABRAS[opcion]
    return categoria, random.choice(lista)


def jugar():
    print("\n=== JUEGO DEL AHORCADO (AVANCE PASO 1) ===")
    categoria, palabra = elegir_palabra()
    vidas = 6
    acertadas = []
    falladas = []

    while vidas > 0:
        print(f"\nCategoría: {categoria} | Vidas restantes: {vidas} | Falladas: {', '.join(falladas)}")

        tablero = [letra if letra in acertadas else "_" for letra in palabra]
        print("Palabra: " + " ".join(tablero))

        if "_" not in tablero:
            print(f"\n¡Ganaste! La palabra era {palabra}.")
            return

        letra = input("Ingresa una letra: ").upper().strip()

        if len(letra) != 1 or not letra.isalpha():
            print("Escribe solo UNA letra válida.")
            continue

        if letra in acertadas or letra in falladas:
            print("Ya usaste esa letra.")
            continue

        if letra in palabra:
            print("¡Acierto!")
            acertadas.append(letra)
        else:
            print("Fallaste.")
            falladas.append(letra)
            vidas -= 1

    print(f"\nPerdiste. La palabra secreta era: {palabra}")


if __name__ == "__main__":
    jugar()

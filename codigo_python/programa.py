import random

# Diccionario de categorías y palabras secretas disponibles
PALABRAS = {
    "1": ("Tecnología", ["PYTHON", "ALGORITMO", "VARIABLE", "INTERNET", "SERVIDOR"]),
    "2": ("Países", ["ECUADOR", "COLOMBIA", "ARGENTINA", "ESPANA", "MEXICO"]),
    "3": ("Animales", ["TORTUGA", "ELEFANTE", "DELFIN", "JAGUAR", "CONDOR"])
}


def elegir_palabra():
    """Muestra las categorías, valida la elección y devuelve una palabra al azar."""
    print("\nCategorías: 1. Tecnología | 2. Países | 3. Animales")
    opcion = input("Elige 1, 2 o 3: ").strip()

    # Bucle repetitivo para asegurar una opción válida
    while opcion not in PALABRAS:
        opcion = input("Opción inválida. Elige 1, 2 o 3: ").strip()

    categoria, lista_palabras = PALABRAS[opcion]
    return categoria, random.choice(lista_palabras)


def mostrar_estado(categoria, vidas, falladas, tablero):
    """Muestra en consola los datos de la partida y el progreso de la palabra."""
    print(f"\nCategoría: {categoria} | Vidas restantes: {vidas} | Falladas: {', '.join(falladas)}")
    print("Palabra: " + " ".join(tablero))


def jugar():
    """Ejecuta una partida completa del juego del Ahorcado."""
    print("\n=== JUEGO DEL AHORCADO (VERSIÓN FINAL) ===")
    categoria, palabra = elegir_palabra()
    vidas = 6
    acertadas = []
    falladas = []

    # Bucle principal de la partida mientras queden vidas
    while vidas > 0:
        tablero = [letra if letra in acertadas else "_" for letra in palabra]
        mostrar_estado(categoria, vidas, falladas, tablero)

        # Condicional de victoria: no quedan espacios ocultos
        if "_" not in tablero:
            puntaje = vidas * 100
            print(f"\n¡Ganaste! La palabra era {palabra}. Puntaje: {puntaje}")
            return

        letra = input("Ingresa una letra: ").upper().strip()

        # Validación de entrada: exactamente una letra del alfabeto
        if len(letra) != 1 or not letra.isalpha():
            print("Escribe solo UNA letra válida.")
            continue

        # Validación de duplicados: evita repetir letras ya probadas
        if letra in acertadas or letra in falladas:
            print("Ya usaste esa letra.")
            continue

        # Condicional de acierto o error
        if letra in palabra:
            print("¡Acierto!")
            acertadas.append(letra)
        else:
            print("Fallaste.")
            falladas.append(letra)
            vidas -= 1

    # Mensaje de derrota al agotarse las vidas
    print(f"\nPerdiste. La palabra secreta era: {palabra}")


if __name__ == "__main__":
    # Bucle externo para permitir jugar varias partidas seguidas
    while True:
        jugar()
        seguir = input("\n¿Jugar de nuevo? (S/N): ").upper().strip()
        if seguir != "S":
            print("¡Gracias por jugar!")
            break

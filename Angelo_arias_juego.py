# proyecto final - juego en python 
# Nombre: Angelo Jordany Arias lorenzo
# juego: adivina el pokemon
# fecha: 25/10/25 
# carrera: Ingenieria en sistemas 
import random
import time

# -------------------------------
# Datos del juego
def inicializar_datos():
    return [
        {"nombre": "pikachu", "pistas": ["⚡ Es eléctrico y travieso","🐭 Tiene mejillas que guardan energía","🌩️ Compañero leal de Ash Ketchum"]},
        {"nombre": "charmander", "pistas": ["🔥 Es de tipo fuego","🌋 Su cola siempre arde","🧡 Evoluciona en Charmeleon"]},
        {"nombre": "bulbasaur", "pistas": ["🍃 Tipo planta y veneno","🌱 Tiene una semilla en la espalda","💚 Uno de los iniciales de Kanto"]},
        {"nombre": "squirtle", "pistas": ["💦 Tipo agua","🐢 Parece una tortuguita","🌊 Lanza chorros de agua potentes"]},
        {"nombre": "jigglypuff", "pistas": ["🎤 Canta para dormir a otros","🌸 Tipo normal y hada","😤 Se enoja si la ignoran"]},
        {"nombre": "snorlax", "pistas": ["😴 Ama dormir y comer","🍔 Tipo normal","🪶 Bloquea caminos por su tamaño"]},
        {"nombre": "eevee", "pistas": ["🌈 Tiene muchas evoluciones","🦊 Pelaje marrón y cola esponjosa","💎 Evoluciona con piedras especiales"]},
        {"nombre": "gengar", "pistas": ["👻 Tipo fantasma","🌒 Sonríe de manera traviesa","🕯️ Vive en lugares oscuros"]},
        {"nombre": "psyduck", "pistas": ["🌀 Sufre de dolores de cabeza","🦆 Tipo agua","🔮 Libera poderes psíquicos sin querer"]}
    ]

# -------------------------------
# Menú principal
def mostrar_menu():
    print("\n🌟✨ ¡Bienvenido a ADIVINA EL POKÉMON! ✨🌟")
    print("1️⃣ Iniciar partida")
    print("2️⃣ Ver reglas")
    print("3️⃣ Salir")

def mostrar_reglas():
    print("\n📖 REGLAS DEL JUEGO 📖")
    print("""
1. Se elegirá un Pokémon al azar.
2. Recibirás tres pistas para adivinarlo.
3. Tienes tres intentos por ronda.
4. Cada acierto te da un punto.
5. Puedes jugar solo o con un amigo.
6. ¡Usa tu intuición Pokémon y diviértete! 🌟
""")

# -------------------------------
# Elegir modo de juego
def elegir_modo():
    while True:
        modo = input("¿Cuántos jugadores? (1 o 2): ").strip()
        if modo in ["1", "2"]:
            return int(modo)
        else:
            print("❌ Por favor ingresa 1 o 2 jugadores.")

# -------------------------------
# Juego principal
def jugar():
    pokemones = inicializar_datos()
    random.shuffle(pokemones)
    modo = elegir_modo()
    puntajes = [0, 0]

    for ronda, pokemon in enumerate(pokemones, 1):
        print(f"\n🌟 RONDA {ronda} 🌟")
        random.shuffle(pokemon["pistas"])
        jugador_actual = (ronda - 1) % modo

        print(f"\n🎮 Turno del jugador {jugador_actual + 1}")
        for intento in range(3):
            print(f"Pista {intento + 1}: {pokemon['pistas'][intento]}")
            respuesta = input("👉 ¿Quién es ese Pokémon?: ").strip().lower()

            if respuesta == pokemon["nombre"]:
                print(f"✅ ¡Correcto! Era {pokemon['nombre'].capitalize()} 🎉")
                puntajes[jugador_actual] += 1
                break
            else:
                print("❌ No es correcto, intenta de nuevo...")

        else:
            print(f"💀 Te quedaste sin intentos. Era {pokemon['nombre'].capitalize()}.")

        time.sleep(1)

    # Resultados finales
    print("\n🏆 RESULTADOS FINALES 🏆")
    if modo == 1:
        print(f"Tu puntaje final fue: {puntajes[0]} puntos 🎯")
    else:
        print(f"Jugador 1: {puntajes[0]} 🌟 | Jugador 2: {puntajes[1]} 🌟")
        if puntajes[0] > puntajes[1]:
            print("🎉 ¡Jugador 1 gana!")
        elif puntajes[1] > puntajes[0]:
            print("🎉 ¡Jugador 2 gana!")
        else:
            print("🤝 ¡Empate! Ambos son grandes entrenadores.")

# -------------------------------
# Programa principal
def main():
    while True:
        mostrar_menu()
        opcion = input("\nElige una opción (1-3): ").strip()

        if opcion == "1":
            jugar()
        elif opcion == "2":
            mostrar_reglas()
        elif opcion == "3":
            print("\n🌈 ¡Gracias por jugar, maestro Pokémon! Atrápalos todos 🏆")
            break
        else:
            print("❌ Opción inválida, intenta de nuevo.")

# -------------------------------
if __name__ == "__main__":
    main()
    

    



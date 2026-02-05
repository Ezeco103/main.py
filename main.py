print("👋 ¡Hola!")
print("Bienvenido al diccionario de palabras juveniles :)")
print("Escribe una palabra en MAYÚSCULAS y te diré qué significa.")
print("Cuando no quieras seguir, escribe NO.\n")


meme_dict = {
    "LOL": "Una respuesta a algo gracioso",
    "CRINGE": "Algo raro o embarazoso",
    "ROFL": "Una respuesta a una broma",
    "SHEESH": "Ligera desaprobación o sorpresa",
    "CREEPY": "Aterrador o siniestro",
    "AGGRO": "Ponerse agresivo o enojado",
    "BRO": "Amigo cercano",
    "SUS": "Sospechoso",
    "BASED": "Algo muy bueno o admirable",
    "NPC": "Persona que actúa sin pensar mucho",
    "SLAY": "Hacer algo muy bien",
    "W": "Victoria o algo positivo",
    "L": "Fracaso o algo negativo"
}


while True:
    word = input("Escribe una palabra que no entiendas: ")

    if word in meme_dict:
        print("Significado:", meme_dict[word])
    else:
        print("Esa palabra no está en el diccionario.")

    seguir = input("¿Quieres buscar otra palabra? (SI / NO): ")

    if seguir == "NO":
        print("\n Gracias por usar el diccionario juvenil")
        break

    print()

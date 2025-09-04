
frases = input("Ingresa una frase: ")
palabras = frases.split()


for palabra in palabras:
    print(palabra.upper())


buscar = input("¿Qué palabra quieres contar?: ")
print(f"La palabra '{buscar}' aparece {palabras.count(buscar)} veces.")


a_reemplazar = input("¿Qué palabra quieres reemplazar?: ")
nuevo = input("¿Por cuál palabra quieres reemplazarla?: ")


palabras_modificadas = [nuevo if palabra == a_reemplazar else palabra for palabra in palabras]
print("Frase modificada:", " ".join(palabras_modificadas))
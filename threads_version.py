import threading
import time
import os

resultados = {}

def procesar_imagen(nombre):
    print(f"Hilo {threading.get_ident()} procesando {nombre}")

    time.sleep(len(nombre) * 0.2)

    tamaño = len(nombre) * 100
    resultados[nombre] = tamaño

    print(f"{nombre} procesada -> {tamaño} KB")


if __name__ == "__main__":
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    hilos = []

    inicio = time.time()

    for img in imagenes:
        hilo = threading.Thread(target=procesar_imagen, args=(img,))
        hilos.append(hilo)
        hilo.start()

    for h in hilos:
        h.join()

    print("\nRESULTADOS:")
    for img, tam in resultados.items():
        print(f"{img}: {tam} KB")

    print(f"\nTiempo total con hilos: {time.time() - inicio:.2f}s")

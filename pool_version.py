import multiprocessing
import time
import os

def procesar_imagen(nombre):
    print(f"PID {os.getpid()} procesando {nombre}")

    time.sleep(len(nombre) * 0.2)

    tamaño = len(nombre) * 100
    print(f"Procesada {nombre} -> {tamaño} KB")
    return tamaño


if __name__ == "__main__":
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    print("Procesando con Pool...\n")

    inicio = time.time()
    with multiprocessing.Pool(processes=4) as pool:
        resultados = pool.map(procesar_imagen, imagenes)

    print("\nRESULTADOS:")
    for img, res in zip(imagenes, resultados):
        print(f"{img}: {res} KB")

    print(f"\nTiempo total: {time.time() - inicio:.2f}s")

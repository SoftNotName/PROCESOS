import multiprocessing
import time
import os

class ProcesadorImagenes:
    def __init__(self):
        self.imagenes_procesadas = multiprocessing.Value('i', 0)

    def procesar_imagen(self, nombre_imagen, resultado_compartido):
        print(f"Procesando {nombre_imagen} en proceso {os.getpid()}")

        tiempo_procesamiento = len(nombre_imagen) * 0.2
        time.sleep(tiempo_procesamiento)

        tamaño_resultante = len(nombre_imagen) * 100
        resultado_compartido.value = tamaño_resultante

        with self.imagenes_procesadas.get_lock():
            self.imagenes_procesadas.value += 1

        print(f"{nombre_imagen} procesada. Tamaño: {tamaño_resultante}KB")
        return tamaño_resultante


def worker_procesar(procesador, nombre_imagen, resultado):
    procesador.procesar_imagen(nombre_imagen, resultado)


def main():
    procesador = ProcesadorImagenes()
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    procesos = []
    resultados = []

    inicio = time.time()

    for img in imagenes:
        resultado = multiprocessing.Value('i', 0)
        resultados.append(resultado)

        proceso = multiprocessing.Process(
            target=worker_procesar,
            args=(procesador, img, resultado),
        )
        procesos.append(proceso)
        proceso.start()

    for p in procesos:
        p.join()

    tiempo_total = time.time() - inicio

    print("\nRESUMEN FINAL:")
    print(f"Imágenes procesadas: {procesador.imagenes_procesadas.value}")
    print(f"Tiempo total: {tiempo_total:.2f}s")

    for img, res in zip(imagenes, resultados):
        print(f"{img}: {res.value}KB")


if __name__ == "__main__":
    main()

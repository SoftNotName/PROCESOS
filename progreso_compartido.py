import multiprocessing
import time
import os
from tqdm import tqdm

def procesar_imagen(nombre, progreso):
    time.sleep(len(nombre) * 0.2)

    with progreso.get_lock():
        progreso.value += 1


if __name__ == "__main__":
    imagenes = ["foto_familia.jpg", "selfie.png", "paisaje.tiff",
                "documento.pdf", "captura_pantalla.png", "memes.jpg"]

    progreso = multiprocessing.Value("i", 0)
    procesos = []

    with tqdm(total=len(imagenes)) as barra:
        for img in imagenes:
            p = multiprocessing.Process(target=procesar_imagen, args=(img, progreso))
            procesos.append(p)
            p.start()

        terminado = 0
        while terminado < len(imagenes):
            if progreso.value != terminado:
                barra.update(progreso.value - terminado)
                terminado = progreso.value
            time.sleep(0.1)

        for p in procesos:
            p.join()

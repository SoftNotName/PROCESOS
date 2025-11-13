import multiprocessing
import time
import os
from typing import List, Tuple

# --- Clases ---
class ProcesadorImagenes:
    """
    Clase para simular el procesamiento de imágenes.
    Utiliza multiprocessing.Value para un contador compartido.
    """
    def __init__(self):
        # Valor compartido para contar las imágenes procesadas (entero 'i')
        self.imagenes_procesadas = multiprocessing.Value('i', 0)

    def procesar_imagen(self, nombre_imagen: str, resultado_compartido: multiprocessing.Value) -> int:
        """
        Simula el procesamiento de una imagen en un proceso independiente.

        Args:
            nombre_imagen: El nombre del archivo a procesar.
            resultado_compartido: Objeto multiprocessing.Value para almacenar el resultado.
        """
        print(f"Procesando {nombre_imagen} en proceso {os.getpid()}")

        # Simular trabajo intensivo (el tiempo depende de la longitud del nombre)
        tiempo_procesamiento = len(nombre_imagen) * 0.2
        time.sleep(tiempo_procesamiento)

        # Resultado del procesamiento (simulado: longitud * 100)
        tamaño_resultante = len(nombre_imagen) * 100
        resultado_compartido.value = tamaño_resultante

        # Actualizar el contador compartido de imágenes procesadas de forma segura
        with self.imagenes_procesadas.get_lock():
            self.imagenes_procesadas.value += 1

        print(f"{nombre_imagen} procesada. Tamaño: {tamaño_resultante}KB")
        return tamaño_resultante

# --- Funciones Worker ---
def worker_procesar(procesador: ProcesadorImagenes, nombre_imagen: str, resultado: multiprocessing.Value):
    """
    Función wrapper que será ejecutada por cada proceso hijo.
    Llama al método de instancia procesar_imagen.
    """
    procesador.procesar_imagen(nombre_imagen, resultado)

# --- Función Principal ---
def main():
    """Configuración y ejecución principal del procesamiento paralelo."""
    procesador = ProcesadorImagenes()
    imagenes: List[str] = [
        "foto_familia.jpg", "selfie.png", "paisaje.tiff",
        "documento.pdf", "captura_pantalla.png", "memes.jpg"
    ]

    procesos: List[multiprocessing.Process] = []
    resultados: List[multiprocessing.Value] = []

    print("Iniciando procesamiento distribuido de imágenes...")
    inicio = time.time()

    # 1. Crear y lanzar procesos para cada imagen
    for imagen in imagenes:
        # Crear valor compartido para almacenar el resultado de este proceso
        resultado_compartido = multiprocessing.Value('i', 0)
        resultados.append(resultado_compartido)

        proceso = multiprocessing.Process(
            target=worker_procesar,
            args=(procesador, imagen, resultado_compartido)
        )
        procesos.append(proceso)
        proceso.start()

    # 2. Esperar a que todos los procesos terminen (Join)
    for proceso in procesos:
        proceso.join()

    tiempo_total = time.time() - inicio

    # 3. Mostrar Resumen Final
    print("\n" + "="*20)
    print("RESUMEN FINAL")
    print("="*20)
    print(f"✅ Imágenes procesadas: {procesador.imagenes_procesadas.value}")
    print(f"⏱️ Tiempo total de procesamiento paralelo: {tiempo_total:.2f} segundos")
    
    # Calcular el tiempo que habría tardado secuencialmente
    tiempo_secuencial_estimado = sum(len(img) for img in imagenes) * 0.2
    print(f"⏳ Tiempo secuencial estimado: {tiempo_secuencial_estimado:.2f} segundos")

    # 4. Mostrar Resultados Individuales
    print("\nResultados de cada imagen:")
    for imagen, resultado in zip(imagenes, resultados):
        print(f" * {imagen}: {resultado.value}KB")

# --- Punto de Entrada ---
if __name__ == '__main__':
    # Esto asegura que el código solo se ejecute cuando el script es el punto de entrada principal.
    # Es esencial para multiprocessing en Windows.
    main()
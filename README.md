# PRÁCTICA 2 – Procesos en Python (Paralelismo y Distribución)

Este proyecto implementa un sistema de procesamiento distribuido de imágenes
utilizando **procesos**, **multiprocessing.Pool**, **hilos**, y una **barra de progreso compartida**.

📄 Basado en el documento oficial "Práctica 2: Procesos – Processing de Imágenes Distribuido".

---

## 📌 Estructura del Proyecto

Practica-Procesos/
├── base_version.py
├── pool_version.py
├── threads_version.py
├── progreso_compartido.py
└── README.md

yaml
Copiar código

---

## 🚀 Ejecución

Ejecuta cada archivo para ver las diferencias entre métodos.

### 1️⃣ Versión base (procesos individuales)
python base_version.py

shell
Copiar código

### 2️⃣ Versión con Pool
python pool_version.py

shell
Copiar código

### 3️⃣ Versión con Threads
python threads_version.py

shell
Copiar código

### 4️⃣ Barra de progreso compartida
python progreso_compartido.py

yaml
Copiar código

---

## 🧪 Objetivos de la práctica

- Comprender que cada proceso posee memoria aislada.
- Aprender a usar `multiprocessing.Process`.
- Implementar `multiprocessing.Pool`.
- Comparar procesos vs hilos.
- Crear sincronización entre procesos mediante memoria compartida.
- Implementar una barra de progreso dinámica.

---

## 🧠 Preguntas de Reflexión (Respuestas)

### ✔ ¿Por qué cada proceso tiene un PID diferente?
Porque cada proceso es una instancia independiente del programa, creada por el SO con su propia memoria.

### ✔ ¿Cómo se comparten resultados entre procesos?
A través de estructuras especiales como:
- `multiprocessing.Value`
- `multiprocessing.Array`
- `multiprocessing.Manager()`
- `Queue()`  
Variables globales NO funcionan entre procesos.

### ✔ ¿Qué pasa si uso variables globales?
Cada proceso crea su propia copia → no comparten valor → resultados inconsistentes.

---

## 📝 Autor
Práctica implementada por **Saúl Cantos**.
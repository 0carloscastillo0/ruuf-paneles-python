# Tarea Dev Junior - Ruuf

## 🎯 Objetivo

El objetivo de este ejercicio es poder entender tus habilidades como programador/a, la forma en que planteas un problema, cómo los resuelves y finalmente cómo comunicas tu forma de razonar y resultados.

## 🛠️ Problema

El problema a resolver consiste en encontrar la máxima cantidad de rectángulos de dimensiones "a" y "b" (paneles solares) que caben dentro de un rectángulo de dimensiones "x" e "y" (techo).

## 🚀 Cómo Empezar

### Opción 2: Solución en Python
```bash
cd python
python3 main.py
```

## ✅ Casos de Prueba

Tu solución debe pasar los siguientes casos de prueba:
- Paneles 1x2 y techo 2x4 ⇒ Caben 4
- Paneles 1x2 y techo 3x5 ⇒ Caben 7
- Paneles 2x2 y techo 1x10 ⇒ Caben 0

---

## 📝 Tu Solución

[video explicativo de la solución](https://drive.google.com/file/d/1D6d1d6J4sQ6rn-i7wchnmpTWuVHK11DA/view)


---

## 🤔 Supuestos y Decisiones

Para la solución propuesta, se optó por utilizar la librería Pulp de Python, ya que permite definir de forma sencilla un modelo de programación lineal, incluyendo variables binarias, restricciones y función objetivo, y resolverlo para obtener la solución óptima.

La elección de un modelo de programación lineal se justifica porque permite encontrar la solución óptima bajo todas las restricciones del problema, además de ofrecer flexibilidad para representar distintas restricciones de manera estructurada, algo que sería más difícil de manejar usando únicamente ecuaciones matemáticas tradicionales.

Para ejecutar el código correctamente sin errores de importación, se recomienda usar un entorno virtual de Python dentro del codigo del repositorio:

### 1- Crear y activar el entorno virtual

Para Windows:
```bash
python -m venv <nombre_del_entorno>
.\<nombre_del_entorno>\Scripts\activate
```

Para Ubuntu:
```bash
python3 -m venv <nombre_del_entorno>
source <nombre_del_entorno>/bin/activate
```

### 2- Instalar las dependencias
```bash
pip install -r requirements.txt
```

Una vez hecho lo anterior, ahora si se ejecuta el archivo main.py para ver los resultados en consola.

En caso de haber terminado de ejecutar el programa, se recomienda desactivar el entorno virtual:
```bash
deactivate
```
y opcionalmente, eliminar la carpeta del entorno virtual.
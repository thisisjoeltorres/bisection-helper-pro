# 📐 Visualizador del Método de Bisección (Python + Tkinter)

Aplicación gráfica interactiva para **visualizar y comprender el método de bisección** en la resolución de ecuaciones no lineales.  
Desarrollada en **Python** usando **Tkinter**, con fines académicos para la asignatura **Algoritmos Numéricos**.

---

## ✍️ Autor

**Joel Torres**  
Asignatura: Algoritmos Numéricos  
Profesor: Jesús Durán

---

## 🎯 Objetivo del proyecto

Este software tiene como objetivo:

- Aplicar el **método de bisección** para encontrar raíces de funciones continuas.
- Visualizar gráficamente el intervalo \([a,b]\) y el punto medio \(m\) en cada iteración.
- Mostrar de forma clara las evaluaciones \(f(a)\), \(f(b)\) y \(f(m)\).
- Facilitar el entendimiento del **criterio de Bolzano** y la reducción iterativa del intervalo.
- Servir como herramienta didáctica para el aprendizaje del método.

---

## 🧠 Características principales

✅ Evaluación segura de funciones definidas por el usuario  
✅ Modo **Paso a paso**  
✅ Ejecución **automática animada**  
✅ Control de **velocidad de animación**  
✅ Botón de **Pausar / Reanudar**  
✅ Visualización gráfica del intervalo y el punto medio  
✅ Detección automática de la precisión requerida  
✅ Mensajes claros y explicativos por iteración  

---

## 🖥️ Vista general de la aplicación

La interfaz permite ingresar:

- Función \(f(x)\)
- Intervalo inicial \([a, b]\)
- Precisión \(\varepsilon\)

Y muestra:

- Gráfico del intervalo
- Valores numéricos por iteración
- Decisión del subintervalo donde se encuentra la raíz

---

## 🧪 Ejemplos de funciones válidas

```text
x**3 - x - 2
math.sin(x)
math.e**(3*x) - 4

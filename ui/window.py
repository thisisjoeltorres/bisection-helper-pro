import tkinter as tk
from tkinter import messagebox
from logic.bisection import bisection_once, bisection_until_precision

class BisectionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Método de Bisección – Visualizador")
        self.root.geometry("750x580")

        # ---------------- Inputs ----------------
        frame_inputs = tk.Frame(root, padx=10, pady=10)
        frame_inputs.pack()

        tk.Label(frame_inputs, text="Función f(x):").grid(row=0, column=0)
        self.entry_function = tk.Entry(frame_inputs, width=40)
        self.entry_function.grid(row=0, column=1, padx=5)

        tk.Label(frame_inputs, text="a:").grid(row=1, column=0)
        self.entry_a = tk.Entry(frame_inputs, width=15)
        self.entry_a.grid(row=1, column=1, sticky="w")

        tk.Label(frame_inputs, text="b:").grid(row=2, column=0)
        self.entry_b = tk.Entry(frame_inputs, width=15)
        self.entry_b.grid(row=2, column=1, sticky="w")

        tk.Label(frame_inputs, text="Precisión ε:").grid(row=3, column=0)
        self.entry_epsilon = tk.Entry(frame_inputs, width=15)
        self.entry_epsilon.grid(row=3, column=1, sticky="w")

        # ---------------- Buttons ----------------
        frame_buttons = tk.Frame(root, pady=10)
        frame_buttons.pack()

        tk.Button(frame_buttons, text="Un Paso", command=self.do_step).grid(row=0, column=0, padx=10)
        tk.Button(frame_buttons, text="Ejecutar Completo", command=self.run_full).grid(row=0, column=1, padx=10)
        tk.Button(frame_buttons, text="Reiniciar", command=self.reset).grid(row=0, column=2, padx=10)

        # ---------------- Canvas ----------------
        self.canvas = tk.Canvas(root, bg="white", width=700, height=320)
        self.canvas.pack()

        # ---------------- Status ----------------
        self.lbl_status = tk.Label(root, text="", font=("Arial", 12))
        self.lbl_status.pack()

        # Variables internas
        self.func_str = ""
        self.current_a = None
        self.current_b = None
        self.current_c = None

    def reset(self):
        self.canvas.delete("all")
        self.lbl_status.config(text="")
        self.current_a = None
        self.current_b = None
        self.current_c = None

    def do_step(self):
        try:
            if self.current_a is None:
                self.func_str = self.entry_function.get()
                self.current_a = float(self.entry_a.get())
                self.current_b = float(self.entry_b.get())

            a, b, c, fa, fb, fc = bisection_once(
                self.func_str, self.current_a, self.current_b
            )

            self.draw(a, b, c)
            self.lbl_status.config(text=f"Intervalo actual: [{a:.6f}, {b:.6f}]  |  Longitud: {abs(b-a):.6f}")

            self.current_a = a
            self.current_b = b
            self.current_c = c

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def run_full(self):
        try:
            func = self.entry_function.get()
            a = float(self.entry_a.get())
            b = float(self.entry_b.get())
            epsilon = float(self.entry_epsilon.get())

            steps = bisection_until_precision(func, a, b, epsilon)
            self.animate_steps(steps)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def animate_steps(self, steps, idx=0):
        if idx >= len(steps):
            final = steps[-1]
            c = final["c"]

            # Calcular f(c)
            try:
                fc = eval(self.func_str, {"__builtins__": {}}, {"x": c, "math": math})
            except:
                fc = "N/A"

            resumen = (
                f"Método finalizado.\n"
                f"Raíz aproximada: {c:.8f}\n"
                f"Intervalo final: [{final['a']:.8f} , {final['b']:.8f}]\n"
                f"Longitud final: {final['interval_length']:.8f}\n"
                f"Iteraciones totales: {len(steps)}\n"
                f"f(c) = {fc}"
            )
            
            self.lbl_status.config(text=resumen)
            return

        step = steps[idx]
        self.draw(step["a"], step["b"], step["c"])

        self.lbl_status.config(
            text=f"Paso {idx+1} | Intervalo: [{step['a']:.6f}, {step['b']:.6f}] | Longitud: {step['interval_length']:.6f}"
        )

        self.root.after(800, lambda: self.animate_steps(steps, idx+1))

    def draw(self, a, b, c):
        self.canvas.delete("all")

        margin = 50
        left = margin
        right = 700 - margin

        # Evitar división entre cero
        if abs(b - a) < 1e-14:
            b = a + 1e-14

        def scale(x):
            return left + (x - a) / (b - a) * (right - left)

        # Coordenada vertical base
        y = 160

        # ------------------ SOMBREADO DIDÁCTICO ------------------
        # Detectar si se descartó la mitad izquierda o derecha:
        # Si c se convirtió en el nuevo b → descartamos la derecha
        # Si c se convirtió en el nuevo a → descartamos la izquierda
        # Lo sabemos comparando el c actual con el intervalo original

        old_a = self.current_a if self.current_a is not None else a
        old_b = self.current_b if self.current_b is not None else b

        # Sombreado: izquierda o derecha según reduccion
        if abs(a - old_a) < abs(b - old_b):
            # Se descartó lado DERECHO → sombrear (c, b_old)
            shade_left = scale(c)
            shade_right = scale(old_b)
        else:
            # Se descartó lado IZQUIERDO → sombrear (a_old, c)
            shade_left = scale(old_a)
            shade_right = scale(c)

        # Dibujar sombra (rectángulo semitransparente)
        self.canvas.create_rectangle(
            shade_left, y-20, shade_right, y+20,
            fill="gray70", stipple="gray50", width=0
        )

        # ------------------ LÍNEA BASE ------------------
        self.canvas.create_line(left, y, right, y, width=4, fill="black")

        # ----- Estilo de puntos -----
        radius = 10
        bold_font = ("Arial", 12, "bold")

        # ------------------ PUNTO a ------------------
        x_a = scale(a)
        self.canvas.create_oval(x_a-radius, y-radius, x_a+radius, y+radius,
                                fill="#0077ff", outline="black", width=2)
        self.canvas.create_line(x_a, y, x_a, y-40, dash=(4,2), fill="#0077ff", width=2)
        self.canvas.create_text(x_a, y-55, text=f"a = {a:.6f}", fill="#0044aa", font=bold_font)

        # ------------------ PUNTO b ------------------
        x_b = scale(b)
        self.canvas.create_oval(x_b-radius, y-radius, x_b+radius, y+radius,
                                fill="#ff4444", outline="black", width=2)
        self.canvas.create_line(x_b, y, x_b, y-40, dash=(4,2), fill="#ff4444", width=2)
        self.canvas.create_text(x_b, y-55, text=f"b = {b:.6f}", fill="#aa0000", font=bold_font)

        # ------------------ PUNTO c (medio) ------------------
        x_c = scale(c)
        self.canvas.create_oval(x_c-radius, y-radius, x_c+radius, y+radius,
                                fill="#00cc66", outline="black", width=2)
        self.canvas.create_line(x_c, y, x_c, y+40, dash=(3,2), fill="#00aa55", width=2)
        self.canvas.create_text(x_c, y+55, text=f"c = {c:.6f}", fill="#008833", font=bold_font)

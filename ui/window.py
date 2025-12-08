import tkinter as tk
from tkinter import messagebox
from logic.bisection import bisection_once, bisection_until_precision

# Codigo escrito por Joel Alejandro Torres Cañas
# Algoritmos Numéricos – Prof. Jesús Durán

class BisectionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Método de Bisección – Visualizador")
        self.root.geometry("820x680")

        self.epsilon = None
        self.iteration = 0
        self.paused = False
        self.steps = []
        self.step_index = 0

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

        self.btn_pause = tk.Button(
            frame_buttons, text="Pausar", state="disabled",
            command=self.toggle_pause
        )
        self.btn_pause.grid(row=0, column=3, padx=10)

        # ---------------- Velocidad ----------------
        frame_speed = tk.Frame(root, pady=5)
        frame_speed.pack()

        tk.Label(frame_speed, text="Velocidad animación (ms):").pack(side="left")

        self.speed_scale = tk.Scale(frame_speed, from_=100, to=2000,
                                    orient="horizontal", length=250)
        self.speed_scale.set(800)
        self.speed_scale.pack(side="left")

        # ---------------- Canvas ----------------
        self.canvas = tk.Canvas(root, bg="white", width=770, height=320)
        self.canvas.pack()

        # ---------------- Status ----------------
        self.lbl_status = tk.Label(root, text="", font=("Arial", 12), justify="left")
        self.lbl_status.pack()

        # Estado interno
        self.func_str = ""
        self.current_a = None
        self.current_b = None

    # ---------- Utilidad ----------
    def fmt(self, x):
        return f"{x:.3e}" if isinstance(x, (int, float)) else "N/A"
    
    def toggle_pause(self):
        self.paused = not self.paused

        if self.paused:
            self.btn_pause.config(text="Reanudar")
        else:
            self.btn_pause.config(text="Pausar")
            self.animate_steps()

    # ---------- Reset ----------
    def reset(self):
        self.canvas.delete("all")
        self.lbl_status.config(text="")
        self.current_a = None
        self.current_b = None
        self.epsilon = None
        self.iteration = 0
        self.paused = False
        self.btn_pause.config(state="disabled", text="Pausar")


    # ---------- Un paso ----------
    def do_step(self):
        try:
            if self.current_a is None:
                self.func_str = self.entry_function.get()
                self.current_a = float(self.entry_a.get())
                self.current_b = float(self.entry_b.get())
                self.epsilon = float(self.entry_epsilon.get())
                self.iteration = 0

            if abs(self.current_b - self.current_a) < self.epsilon:
                self.lbl_status.config(
                    text=f"✅ Precisión alcanzada\nRaíz ≈ {self.current_a:.8f}"
                )
                return

            a, b, m, fa, fb, fm = bisection_once(
                self.func_str, self.current_a, self.current_b
            )

            self.iteration += 1
            self.draw(a, b, m)

            texto = self.build_iteration_text(a, b, m, fa, fb, fm)
            self.lbl_status.config(text=texto)

            self.current_a = a
            self.current_b = b

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ---------- Completo ----------
    def run_full(self):
        try:
            self.iteration = 0
            self.func_str = self.entry_function.get()

            a = float(self.entry_a.get())
            b = float(self.entry_b.get())
            self.epsilon = float(self.entry_epsilon.get())

            self.current_a = a
            self.current_b = b

            self.steps = bisection_until_precision(
                self.func_str, a, b, self.epsilon
            )

            self.step_index = 0
            self.paused = False
            self.btn_pause.config(state="normal", text="Pausar")

            self.animate_steps()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def animate_steps(self):
        if self.paused:
            return

        if self.step_index >= len(self.steps):
            final = self.steps[-1]
            self.lbl_status.config(
                text=(
                    f"Método finalizado\n"
                    f"Raíz aproximada ≈ {final['c']:.8f}\n"
                    f"Intervalo final: [{final['a']:.8f}, {final['b']:.8f}]\n"
                    f"Longitud final: {final['interval_length']:.3e}\n"
                    f"Iteraciones: {len(self.steps)}"
                )
            )
            self.btn_pause.config(state="disabled")
            return

        step = self.steps[self.step_index]
        self.iteration += 1

        self.draw(step["a"], step["b"], step["c"])

        texto = self.build_iteration_text(
            step["a"], step["b"], step["c"],
            step["fa"], step["fb"], step["fc"],
            finished=(self.step_index == len(self.steps) - 1)
        )

        self.lbl_status.config(text=texto)

        self.step_index += 1

        self.root.after(
            self.speed_scale.get(),
            self.animate_steps
        )

    # ---------- Texto ----------
    def build_iteration_text(self, a, b, m, fa, fb, fm, finished=False):
        error = abs(b - a)

        texto = (
            f"Iteración {self.iteration}\n"
            f"a = {a:.8f}   b = {b:.8f}   m = {m:.8f}\n"
            f"f(a) = {self.fmt(fa)}   f(b) = {self.fmt(fb)}   f(m) = {self.fmt(fm)}\n"
            f"|b − a| = {error:.3e}     ε = {self.epsilon:.3e}\n"
        )

        texto += (
            "f(a)·f(m) < 0 ⇒ raíz en [a, m]\n"
            if fa * fm < 0
            else "f(m)·f(b) < 0 ⇒ raíz en [m, b]\n"
        )

        if finished:
            texto += f"\n✅ Precisión alcanzada\nRaíz ≈ {m:.8f}"

        return texto

    # ---------- Dibujo ----------
    def draw(self, a, b, c):
        self.canvas.delete("all")

        margin = 50
        left = margin
        right = 700 - margin
        y = 160

        if abs(b - a) < 1e-14:
            b = a + 1e-14

        def scale(x):
            return left + (x - a) / (b - a) * (right - left)

        self.canvas.create_line(left, y, right, y, width=6)

        def point(x, color, label, dy):
            X = scale(x)
            r = 10
            self.canvas.create_oval(X-r, y-r, X+r, y+r,
                                    fill=color, outline="black")
            self.canvas.create_text(X, y+dy, text=label, font=("Arial", 11, "bold"))

        point(a, "#0077ff", f"a = {a:.5f}", -45)
        point(b, "#ff4444", f"b = {b:.5f}", -45)
        point(c, "#00cc66", f"m = {c:.5f}", 45)

# math.e**(3*x)-4
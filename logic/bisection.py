import math

def evaluate_function(func_str, x):
    """
    Evalúa la función dada por el usuario de forma segura.
    Permite: x, math.*, sin, cos, exp, etc.
    """
    try:
        return eval(func_str, {"__builtins__": {}}, {"x": x, "math": math})
    except Exception as e:
        raise ValueError(f"Error evaluando la función: {e}")


def bisection_once(func_str, a, b):
    """
    Realiza UNA iteración clásica del método de bisección.
    Devuelve: (nuevo_a, nuevo_b, c, f(a), f(b), f(c))
    """
    fa = evaluate_function(func_str, a)
    fb = evaluate_function(func_str, b)

    if fa * fb >= 0:
        raise ValueError("f(a) y f(b) deben tener signos opuestos (condición de Bolzano).")

    c = (a + b) / 2
    fc = evaluate_function(func_str, c)

    if fa * fc < 0:
        return a, c, c, fa, fb, fc
    else:
        return c, b, c, fa, fb, fc


def bisection_until_precision(func_str, a, b, epsilon):
    """
    Corre el método completo hasta que |b - a| < epsilon.
    Devuelve una lista de pasos, donde cada paso es:
    {
        "a": a,
        "b": b,
        "c": c,
        "interval_length": |b - a|
    }
    """
    steps = []

    while abs(b - a) >= epsilon:
        a, b, c, fa, fb, fc = bisection_once(func_str, a, b)

        steps.append({
            "a": a,
            "b": b,
            "c": c,
            "fa": fa,
            "fb": fb,
            "fc": fc,
            "interval_length": abs(b - a)
        })

    return steps

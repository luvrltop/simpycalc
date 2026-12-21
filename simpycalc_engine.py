"""SimpyCalc's math: text in, result out. No GUI here, so any window can use it."""
import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application,
                                        parse_expr, standard_transformations)

# standard: numbers, unknown names become symbols (x, y), 5!
# + implicit multiplication and application: 2x, 2(3+1), sin x
# + convert_xor: ^ means power (in plain Python ^ is XOR)
TRANSFORMS = standard_transformations + (implicit_multiplication_application, convert_xor)

# What the buttons write -> what SymPy understands.
REPLACEMENTS = {"√": "sqrt ", "π": "pi", "×": "*", "÷": "/", "−": "-", ";": ","}
NAMES = {"ln": sp.log, "log10": lambda x: sp.log(x, 10)}


def parse(text, ans=0):
    """Turn calculator text into a SymPy expression."""
    for old, new in REPLACEMENTS.items():
        text = text.replace(old, new)
    return parse_expr(text, local_dict={**NAMES, "ans": ans}, transformations=TRANSFORMS)


def calculate(text, ans=0):
    """Return (exact, approx). An equation like 'x^2 = 4' is solved: both are lists then."""
    if "=" in text:
        left, right = text.split("=", 1)
        solutions = sp.solve(sp.Eq(parse(left, ans), parse(right, ans)))
        return solutions, [sp.N(s) for s in solutions]
    exact = parse(text, ans)
    return exact, sp.N(exact)


if __name__ == "__main__":
    # Try it in the terminal: python calc_engine.py
    while True:
        print(calculate(input("> ")))
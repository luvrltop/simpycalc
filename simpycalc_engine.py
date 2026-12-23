"""SimpyCalc's math: text in, result out. No GUI here, so any window can use it."""
import ast
import math

import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application,
                                        standard_transformations, stringify_expr)

# standard: numbers, unknown names become symbols (x, y), 5!
# + implicit multiplication and application: 2x, 2(3+1), sin x
# + convert_xor: ^ means power (in plain Python ^ is XOR)
TRANSFORMS = standard_transformations + (implicit_multiplication_application, convert_xor)

# What the buttons write -> what SymPy understands.
REPLACEMENTS = {"√": "sqrt ", "π": "pi", "×": "*", "÷": "/", "−": "-", ";": ","}
MAX_DIGITS = 4_000       # longer exact results freeze the window or can't be printed
MAX_FACTORIAL = 1_300


def safe_pow(base, exponent):
    """base ** exponent, but refuses results that are too long to calculate."""
    base, exponent = sp.sympify(base), sp.sympify(exponent)
    if base.is_Rational and exponent.is_Rational:
        size = max(abs(base.p), base.q)
        if size > 1 and abs(exponent) * math.log10(size) > MAX_DIGITS:
            raise ValueError("Result too large")
    return base ** exponent


def limited(function):
    """The same factorial function, but it refuses numbers that are too large to calculate."""
    def wrapper(n):
        n = sp.sympify(n)
        if n.is_number and n > MAX_FACTORIAL:
            raise ValueError("Result too large")
        return function(n)
    return wrapper


class _SafePowers(ast.NodeTransformer):
    """Turns every a ** b into safe_pow(a, b)."""

    def visit_BinOp(self, node):
        self.generic_visit(node)
        if isinstance(node.op, ast.Pow):
            return ast.Call(ast.Name("safe_pow", ast.Load()), [node.left, node.right], [])
        return node


NAMES = {"ln": sp.log, "log10": lambda x: sp.log(x, 10),
         "factorial": limited(sp.factorial),
         "factorial2": limited(sp.factorial2), "safe_pow": safe_pow}
SYMPY_NAMES = {}
exec("from sympy import *", SYMPY_NAMES)


def parse(text, ans=0):
    """Turn calculator text into a SymPy expression."""
    for old, new in REPLACEMENTS.items():
        text = text.replace(old, new)
    names = {**NAMES, "ans": sp.sympify(ans)}
    code = stringify_expr(text, names, SYMPY_NAMES, TRANSFORMS)
    tree = _SafePowers().visit(ast.parse(code.strip(), mode="eval"))
    return eval(compile(ast.fix_missing_locations(tree), "<calc>", "eval"), SYMPY_NAMES, names)


def calculate(text, ans=0):
    """Return (exact, approx). An equation like 'x^2 = 4' is solved: both are lists then."""
    if "=" in text:
        left, right = text.split("=", 1)
        solutions = sp.solve(sp.Eq(parse(left, ans), parse(right, ans)))
        return solutions, [sp.N(s) for s in solutions]
    exact = parse(text, ans)
    return exact, sp.N(exact)


if __name__ == "__main__":
    # Try it in the terminal: python simpycalc_engine.py
    while True:
        print(calculate(input("> ")))
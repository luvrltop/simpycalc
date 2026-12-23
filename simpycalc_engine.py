"""SimpyCalc's math: text in, result out. No GUI here, so any window can use it."""
import ast

import mpmath
import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application,
                                        standard_transformations, stringify_expr)

# standard: numbers, unknown names become symbols (x, y), 5!
# + implicit multiplication and application: 2x, 2(3+1), sin x
# + convert_xor: ^ means power (in plain Python ^ is XOR)
TRANSFORMS = standard_transformations + (implicit_multiplication_application, convert_xor)

# What the buttons write -> what SymPy understands.
REPLACEMENTS = {"√": "sqrt ", "π": "pi", "×": "*", "÷": "/", "−": "-", ";": ","}
# Longer exact results freeze the window or can't be printed, so they are calculated approximately.
MAX_DIGITS = 4_000
MAX_FACTORIAL = 1_300
PRECISION = 30           # digits kept in an approximate result
# Past these even an approximate result is refused.
MAX_EXPONENT = 10**12
MAX_APPROX_FACTORIAL = 10**10


def safe_pow(base, exponent):
    """base ** exponent: exact while it's short enough, otherwise approximate."""
    base, exponent = sp.sympify(base), sp.sympify(exponent)
    if base.is_number and exponent.is_number and base.is_real and exponent.is_real and base != 0:
        size = max(abs(base.p), base.q) if base.is_Rational else abs(base)
        digits = abs(exponent * sp.log(size, 10).evalf())
        if digits > MAX_EXPONENT:
            raise ValueError("Result too large")
        if digits > MAX_DIGITS:
            return base.evalf(PRECISION) ** exponent
    return base ** exponent


def big_factorial(n):
    """n!: exact while it's short enough, otherwise approximate."""
    n = sp.sympify(n)
    if n.is_number and n > MAX_FACTORIAL:
        if n > MAX_APPROX_FACTORIAL:
            raise ValueError("Result too large")
        with mpmath.workdps(PRECISION):
            return sp.Float(mpmath.factorial(n), PRECISION)
    return sp.factorial(n)


def limited(function):
    """The same factorial function, but it refuses numbers that are too large to calculate."""
    def wrapper(n):
        n = sp.sympify(n)
        if n.is_number and n > MAX_FACTORIAL:
            raise ValueError("Result too large")
        return function(n)
    return wrapper


def check_digits(value):
    """Refuse an approximate number so big that its last digits, even the ones, are unknown."""
    value = sp.sympify(value)
    if value.is_number and value.has(sp.Float) and abs(value) > 10**PRECISION:
        raise ValueError("Not accurate enough")
    return value


def safe_mod(a, b):
    """a % b, but refuses inaccurate numbers: the remainder would be wrong."""
    return check_digits(a) % check_digits(b)


def accurate(function):
    """The same function, but it refuses inaccurate numbers: wrong result, or the window freezes."""
    def wrapper(x):
        return function(check_digits(x))
    return wrapper


class _SafePowers(ast.NodeTransformer):
    """Turns every a ** b into safe_pow(a, b) and a % b into safe_mod(a, b)."""

    def visit_BinOp(self, node):
        self.generic_visit(node)
        name = {ast.Pow: "safe_pow", ast.Mod: "safe_mod"}.get(type(node.op))
        if name:
            return ast.Call(ast.Name(name, ast.Load()), [node.left, node.right], [])
        return node


NAMES = {"ln": sp.log, "log10": lambda x: sp.log(x, 10),
         "factorial": big_factorial,
         "factorial2": limited(sp.factorial2), "safe_pow": safe_pow, "safe_mod": safe_mod}
for _name in ("sin", "cos", "tan", "exp", "sinh", "cosh", "tanh", "gamma"):
    NAMES[_name] = accurate(getattr(sp, _name))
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
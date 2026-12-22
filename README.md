# SimpyCalc

A simple desktop calculator for Windows, inspired by [SpeedCrunch](https://heldercorreia.bitbucket.io/speedcrunch/).
Built with Python, [SymPy](https://www.sympy.org/) and [ttkbootstrap](https://ttkbootstrap.readthedocs.io/).

## Features

- Type a whole expression and see the result as you type
- History of past calculations
- Solves equations, such as `x^2 = 4`
- Implicit multiplication, such as `2(3+1)`
- Reuse the last result with `ans`
- Keypad for common functions

## Examples

| Input | Result |
| --- | --- |
| `2(3+1)` | 8 |
| `√(2)` | 1.41421356237310 |
| `5!` | 120 |
| `sin(π/2)` | 1 |
| `root(27;3)` | 3 |
| `17%5` (remainder) | 2 |
| `2x+3=7` | [2] |


## Run from source

Requires Python 3.

```powershell
git clone https://github.com/luvrltop/simpycalc.git
cd simpycalc
python -m venv .venv
.venv\Scripts\python.exe -m pip install sympy ttkbootstrap
.venv\Scripts\python.exe simpycalc.py
```

## Build the .exe

```powershell
.venv\Scripts\python.exe -m pip install pyinstaller
.venv\Scripts\python.exe build_simpycalc.py
```

The app is created in `dist\SimpyCalc`. Keep the whole folder together, because `SimpyCalc.exe` needs the files next to it.

## License

[MIT](LICENSE)

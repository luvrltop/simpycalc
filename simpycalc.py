import tkinter as tk
from theming import brand #custom themes
from theming.title_bar_color import color_titlebar
import ttkbootstrap as tb
from core.paths import resource_path

from theming.themes import blend, readable_text
import simpycalc_engine

VERSION = "v1.0.1"

KEYS = [
    ["7", "8", "9", "÷", "√", "x^2", "*10^x", "exp", "C", "DEL"],
    ["4", "5", "6", "x", "x^y", "root", "ln", "log10", "π", "ans"],
    ["1", "2", "3", "-", "sin", "asin", "cos", "acos", "(", ")"],
    ["0", ".", "=", "+", "tan", "atan", "mod", ";", "%", "!"],
]
# What a key types into the entry, when it isn't its own label.
KEY_INPUT = {
    "÷": "/", "x": "*",
    "√": "√(", "x^2": "^2", "*10^x": "*10^", "x^y": "^", "root": "root(",
    "exp": "exp(", "ln": "ln(", "log10": "log10(",
    "sin": "sin(", "asin": "asin(", "cos": "cos(", "acos": "acos(",
    "tan": "tan(", "atan": "atan(",
    "mod": "%", "%": "/100",
}
OPERATORS = {"÷", "x", "-", "+"}


class CalculatorWindow:

    def __init__(self):
        self.window = None
        self.history = None     # tk.Text: past calculations
        self.entry = None       # what you type
        self.preview = None     # tb.Label under the entry: "≈ 4.24264"
        self.ans = 0            # last result, for the "ans" key
        self.past = []          # past expressions, for ↑ / ↓
        self.text_var = None    # tk.StringVar: the entry's text; changing it updates the preview
        self.key_styles = set() # the Calc.* button styles; a theme change forgets their font
        self.keypad = None
        
    
    def open(self):

        self.window = tb.Window(theme="groove-light")
        self.window.title(f"SimPyCalc - {VERSION}")
        
        self.window.iconbitmap(resource_path("simpycalc_icon.ico"))
        
        self.build()
        self.fit_minsize()
        self.window.protocol("WM_DELETE_WINDOW", self.quit_app)
        color_titlebar(self.window)
        self.window.mainloop()

    def build(self):
        """History, entry, preview and keypad, top to bottom."""
        
        # history
        history_frame = tb.Frame(self.window)
        history_frame.pack(fill="both", expand=True, padx=10, pady=(10,0))
        
        scrollbar = tb.Scrollbar(history_frame, bootstyle="primary-round", orient="vertical")
        scrollbar.pack(side="right", fill="y")
        self.history = tk.Text(history_frame, wrap="word",
                            yscrollcommand=scrollbar.set, height=10, cursor="arrow")
        self.history.pack(side="left", fill="both", expand=True)
        scrollbar.configure(command=self.history.yview)
        self.history.configure(state="disabled", highlightthickness=0, padx=14, pady=10)

        # entry for calculations
        self.text_var = tk.StringVar()
        self.entry = tb.Entry(self.window, textvariable=self.text_var)
        self.entry.pack(fill="x", pady=10, padx=10)
        self.text_var.trace_add("write", self.update_preview)
        self.entry.bind("<Return>", self.calculate)
        
        self.entry.focus_set()
        # preview stuff
        self.preview = tb.Label(self.window, bootstyle="primary")
        self.preview.pack(anchor="w", padx=14, pady=(2, 10))
        # keypad
        self.keypad = tb.Frame(self.window)
        self.keypad.pack(fill="x", padx=10, pady=(0, 10), side="bottom")

        for r, row in enumerate(KEYS):
            for c, key in enumerate(row):
                button = tb.Button(self.keypad, text = key, bootstyle=self.key_style(key), 
                                command=lambda k=key: self.key_click(k), takefocus=False)
            
                calc_style = f"Calc.{button.cget('style')}"
                self.key_styles.add(calc_style)
                button.configure(style=calc_style)
                button.grid(row=r, column=c, sticky="nsew", padx=2, pady=2)

        for c in range(len(KEYS[0])):
            self.keypad.grid_columnconfigure(c, weight=1, uniform="keys")

        self.apply_styles()

    def apply_styles(self):
        """Colour the keys and the history so they stay readable in any theme.

        Outlined keys get the theme's text colour and a soft border. Filled keys get white
        or near-black text, whichever stands out better. Run this again if the theme changes.
        """
        style, colors = self.window.style, self.window.style.colors
        edge = blend(colors.fg, colors.bg, 0.55)          # a soft border, between text and background
        for name in self.key_styles:                      # e.g. "Calc.primary.Outline.TButton"
            if ".Outline." in name:
                style.configure(name, foreground=colors.fg, bordercolor=edge, darkcolor=edge, lightcolor=edge)
            else:
                color = colors.get(name.split(".")[1])    # "primary" or "danger"
                style.configure(name, foreground=readable_text(color))

        panel = blend(colors.bg, colors.fg, 0.06)         # history: just a shade off the background
        self.history.configure(background=panel, foreground=colors.fg,
                            highlightthickness=2, highlightbackground=edge, highlightcolor=edge)
        self.history.tag_configure("result", foreground=colors.success)
        self.history.tag_configure("error", foreground=colors.danger)


    def fit_minsize(self):
        """The smallest window that still fits everything."""
        self.window.update_idletasks()
        self.window.minsize(self.window.winfo_reqwidth(), self.window.winfo_reqheight())

# for possible theme changing function
#    def refresh(self):
#        """After a theme, font or language change."""
#        self.apply_styles()
#        self.fit_minsize()


    def key_style(self, key):
        """= success, operators secondary, digits primary, the rest outlined."""
        if key == "=":
            return "primary"
        if key in OPERATORS:
            return "danger"
        if key.isdigit() or key == ".":
            return "primary"#"primary"
        return "primary-outline"



    def key_click(self, key):
        """= calculates, C clears, DEL deletes one character, the rest type KEY_INPUT[key] (or the key)."""
        if key=="=":
            self.calculate()
            return
        if key=="C":
            self.entry.delete(0, "end")
        elif key=="DEL":
            position = self.entry.index("insert") #cursor placement
            if position > 0:
                self.entry.delete(position - 1)

        else:
            self.entry.insert("insert", KEY_INPUT.get(key, key))
        self.entry.focus_set()
        

    def calculate(self, event=None):
        """calculator_engine.calculate(text, self.ans) -> add to history, save ans, clear the entry."""
        text = self.entry.get().strip()

        if not text:
            return  
        try:
            exact, approx = simpycalc_engine.calculate(text, self.ans)
        except Exception as error:
            message = "Undefined" if isinstance(error, ZeroDivisionError) else "Error"
            self.history.configure(state="normal")
            self.history.insert("end", f"{text}\n")
            self.history.insert("end", f"= {message}\n\n", "error")
            self.history.configure(state="disabled")
            self.history.see("end")
            return
        
        if not isinstance(exact, list):      # an equation gives a list of solutions: not a good ans
            self.ans = exact
        self.past.append(text)

        if isinstance(exact, list) or (exact.is_Integer and abs(exact) < 10**30):
            result = f"= {exact}"
        else:
            result = f"= {approx}"

        self.history.configure(state="normal")
        self.history.insert("end", f"{text}\n")                 # the expression: normal colour
        self.history.insert("end", f"{result}\n\n", "result")   # the result: success colour
        self.history.configure(state="disabled")
        self.history.see("end")

        self.entry.delete(0, "end")
        self.preview.configure(text="")


    def update_preview(self, *args):
        """Show the approximate result while typing; show nothing if the text isn't valid yet."""
        text = self.text_var.get().strip()
        if not text:
            self.preview.configure(text="")
            return
        try:
            exact, approx = simpycalc_engine.calculate(text, self.ans)
        except ZeroDivisionError:
            self.preview.configure(text="Undefined", bootstyle="danger")
            return
        except Exception:
            self.preview.configure(text="Syntax error", bootstyle="danger")
            return
                                    #f"≈ {approx}"
        self.preview.configure(text=f"= {approx}", bootstyle="primary")

    def quit_app(self):
        self.window.destroy()


if __name__ == "__main__":
    calc = CalculatorWindow()
    calc.open()

import ctypes
import sys


def color_titlebar(window):
    """Paint the Windows 11 title bar with the theme's background color."""
    if sys.platform != "win32":
        return
    window.update_idletasks()
    hwnd = ctypes.c_void_p(int(window.wm_frame(), 16))
    colors = window.style.colors

    def rgb(color):
        return [int(color[i:i + 2], 16) for i in (1, 3, 5)]

    def set_attribute(attribute, value):
        value = ctypes.c_int(value)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(
            hwnd, attribute, ctypes.byref(value), ctypes.sizeof(value))

    def colorref(color):  # Windows wants the order blue, green, red
        r, g, b = rgb(color)
        return r | g << 8 | b << 16

    set_attribute(20, int(sum(rgb(colors.bg)) < 384))  # dark theme: light _ □ X
    set_attribute(35, colorref(colors.bg))             # title bar
    set_attribute(36, colorref(colors.fg))             # title text
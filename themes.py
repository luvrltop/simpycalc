import random
# The themes in the Settings list, in groups: (lang key of the group's heading, {shown name: ttkbootstrap theme}).
# The first group has no heading. A theme's shown name is also what the settings and the statistics save.
THEME_GROUPS = [
    (None, {
        "Light": "flatly",
        "Dark": "darkly",
    }),
    ("themegroup_premiumlight", {
        "Linen": "linen",
        "Lotion": "lotion",
        "Phthalo": "phthalo",
        "Matcha": "matcha",
        "Butter": "butter",
        "Sundown": "sundown",
        "Pink tulip": "pinktulip2",
        "Tangerine Dusk": "tangerinedusk",
    }),
    ("themegroup_premiumdark", {
        "Japanese Indigo": "japaneseindigo",
        "Fjord": "fjord",
        "Kiln": "kiln",
        "Koicha": "koicha",
        "Velvet": "velvet",
        "Nocturne": "nocturne",
        "Persimmon": "persimmon",
        "Chartreuse": "chartreuse",
        "Groove": "groove",
    }),
    ("themegroup_accent", {
        "Light Amethyst": "lightamethyst",
        "Dark Amethyst": "darkamethyst",
        "Light Sapphire": "lightsapphire",
        "Dark Sapphire": "darksapphire",
        "Light Emerald": "lightemerald",
        "Dark Emerald": "darkemerald",
        "Royal Blue": "royalblue",
        "Dark Cyan": "darkcyan",
    }),
    ("themegroup_contrast", {
        "Black on White": "blackonwhite",
        "White on Black": "whiteonblack",
        "Dark contrast": "cyborg",
    }),
    ("themegroup_retro", {
        "TempleOS": "templeos",
        "Windows 95": "windows95",
        "Blue Terminal": "blueterminal",
        "IOS calc": "iosstyle",
        "Vaporwave": "vapor",
        "Sunset at Beach": "solar",
        "Bubs": "bubs",
        "Coffee": "beige",
    }),
    ("themegroup_seasonal", {
        "Christmas": "christmas",
        "Halloween": "halloween",
    }),
]
# Not in use:
#   "Remix": "remix",
#   "Banana": "banana",
#   "Icey": "morph",
#   "Ocean": "superhero",
#   "Mint Crocant": "minty",
#   "Carrot": "carrot",
#   "Cosmos": "cosmo",
#   "Green goblin": "greengoblin",
#   "Light Bee": "lightbee",
#   "Dark Bee": "darkbee",
#   "Bed Rock": "bedrock",
#   "Retro": "retro",
#   "Red Revolution": "redrevolution",

# Every theme as one {shown name: ttkbootstrap theme}, in the list's order.
themes = {name: theme for _heading, group in THEME_GROUPS for name, theme in group.items()}

def get_idle_outline(selected_theme):
    return {
        "Light": "#E2E2E2",
        "Dark": "#2E2E2E",
        "Dark contrast": "#292929",
        "IOS calc": "#292929",
        "Sunset at Beach": "#642D54",
        #"Pink tulip": "#fac0e0",
        "Pink tulip": "#f7b9d8",
        "Mint Crocant": "#b6eeee",
        "Red Revolution": "#990608",
        "Ocean": "#3B4B69",
        "Vaporwave": "#281038",
        "Icey": "#E8EDFF",
        "Cosmos": "#04022b",
        #"Green goblin": "#007211",
        "Retro": "#e9e5d4",
        "Blue Terminal": "#2845a0",
        "Carrot": "#ff8c56",
        "Bubs": "#dce9f4",
        "Banana": "#ebc700",
        "Light Sapphire": "#e7e7e7",
        "Dark Sapphire": "#202020",
        "Light Emerald": "#e7e7e7",
        "Dark Emerald": "#202020",
        "Bed Rock": "#777777",
        "Royal Blue": "#1a4372",
        "Coffee": "#f0e8d6",
        "Remix": "#b6df02",
        "Black on White" : "#e7e7e7",
        "White on Black" : "#111111",
        "Dark Cyan" : "#181818",
        "Windows 95" : "#b6b6b6",
        "Halloween" : "#101010",
        "Light Amethyst": "#ffffff",
        "Dark Amethyst": "#111111",
        #"Light Bee": "#111111",
        #"Dark Bee": "#111111"
        "Christmas": "#900002",
        "Koicha": "#300d13",
        "Kiln": "#231e1a",    
        "Groove": "#181818", 
        "Linen": "#eae5dd",
        "Matcha": "#e8e5da",
        "Tangerine Dusk": "#f0ebe4",
        "Nocturne": "#251e29",
        "Fjord": "#262a2e",
        "Velvet": "#2e1e22",
        "Phthalo": "#e6e5e0",
        "Sundown": "#e5dce8",
        "Butter": "#ede5c0",
        "Persimmon": "#2a1f2d",
        "Chartreuse": "#20251c",
        "TempleOS": "#f2f2fa",
        "Lotion": "#eff1f1",
        "Japanese Indigo": "#214956",

    }.get(selected_theme, "#202020")

def get_highlighted_color(selected_theme):
    return {
        "Light": "#51ff00",
        "Dark": "#51ff00",
        "Dark contrast": "#ff009D",
        "IOS calc": "#FF9E20",
        "Sunset at Beach": "#FF009D",
        #"Pink tulip": "#FFE0A8",
        "Pink tulip": "#2f6b4f",
        "Mint Crocant": "#665448",
        "Red Revolution": "#3D0506",
        "Ocean": "#84AFFF",
        "Vaporwave": "#5D2881",
        "Icey": "#82AEFF",
        "Cosmos": "#889113",
        #"Green goblin": "#00FD26",
        "Retro": "#FFD000",
        "Blue Terminal": "#ffff55",
        "Carrot": "#02b875",
        "Bubs": "#e40061",
        "Banana": "#804000",
        "Light Sapphire": "#2b98e0",
        "Dark Sapphire": "#2b98e0",
        "Light Emerald": "#48a11e",
        "Dark Emerald": "#48a11e",
        "Bed Rock": "#FFFFFF",
        "Royal Blue": "#a98e5c",
        "Coffee": "#8d704a",
        "Remix": "#8a00c4",
        "Black on White" : "#000000",
        "White on Black" : "#e7e7e7",
        "Dark Cyan" : "#008b8b",
        "Windows 95" : "#000080",
        "Halloween" : "#FF9E20",
        "Light Amethyst": "#6900c4",
        "Dark Amethyst": "#6900c4",
        #"Light Bee": "#ffffff",
        #"Dark Bee": "#ffffff"
        "Christmas": "#008000",
        "Koicha": "#95ca41",
        "Kiln": "#d9a24f",  
        "Groove": "#1ed760",
        "Linen": "#9f472a",
        "Matcha": "#577036",
        "Tangerine Dusk": "#f64e01",
        "Nocturne": "#cda452",
        "Fjord": "#c13b48",
        "Velvet": "#b64461",
        "Phthalo": "#123f31",
        "Sundown": "#944f30",
        "Butter": "#b62b3c",
        "Persimmon": "#f38452",
        "Chartreuse": "#aed119",
        "TempleOS": "#aa00aa",
        "Lotion": "#16404d",
        "Japanese Indigo": "#fafafa",
        
    }.get(selected_theme, "#A8FFA8")

def random_theme(current):
    """pick a random theme to use from startup"""
    choices = [name for heading, group in THEME_GROUPS if heading != "themegroup_seasonal"
        for name in group if name != current]

    return random.choice(choices)

def _full_hex(color):
    """'#fff' -> '#ffffff'. Some themes write their colours in the short form."""
    color = color.strip()
    if len(color) == 4:   # "#" + 3 digits
        color = "#" + "".join(digit * 2 for digit in color[1:])
    return color


def blend(c1, c2, t):
    """Mix two hex colours: t=0 -> c1, t=1 -> c2. Both #rrggbb and #rgb work."""
    c1, c2 = _full_hex(c1), _full_hex(c2)
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def _luminance(color):
    """How bright a colour looks to the eye, 0 (black) ... 1 (white)."""
    color = _full_hex(color)
    def channel(value):
        value /= 255
        return value / 12.92 if value <= 0.03928 else ((value + 0.055) / 1.055) ** 2.4
    r, g, b = (channel(int(color[i:i + 2], 16)) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(c1, c2):
    """How well two colours stand apart: 1 = the same, 21 = black on white. Text needs about 4.5."""
    lighter, darker = sorted((_luminance(c1), _luminance(c2)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def readable_text(color):
    """White or near-black, whichever reads better on `color`."""
    return max(("#ffffff", "#111111"), key=lambda text: contrast(text, color))


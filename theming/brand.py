# Converted from user.py by ttkb convert-theme.
#
# The 1.x border, inputbg, inputfg, selectbg, selectfg, and active values are
# dropped; 2.x derives them from the anchors below. So are the light and dark
# accents; 2.x derives that pair from the neutral ramp, which
# Theme(neutral=...) sets.
#
# Import this module, then select the theme by name:
#     app = ttk.App(theme="retro-light")

import ttkbootstrap as ttk
class ExactTheme(ttk.Theme):
    """A theme that shows its accent colors exactly as written."""

    def _definition(self, mode):
        definition = super()._definition(mode)
        if definition is not None:
            for role in ("primary", "secondary", "success", "info", "warning", "danger"):
                color = getattr(self, role)
                if color:
                    ramp_color = type(definition.colors.primary)
                    setattr(definition.colors, role, ramp_color(color))
        return definition

ExactTheme(
    name="retro",
    primary="#a3a3a3", secondary="#adb5bd",
    success="#a3a3a3", info="#a6a6a6",
    warning="#000000", danger="#747474",
    light=dict(background="#f9f8df", foreground="#343a40"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="iosstyle",
    primary="#f39c12", secondary="#f39c12",
    success="#f39c12", info="#444444",
    warning="#f39c12", danger="#444444",
    dark=dict(background="#222222", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="pinktulip",
    primary="#ffd5f5", secondary="#222828",
    success="#ffd5f5", info="#ffffff",
    warning="#000000", danger="#fe92d8",
    light=dict(background="#f9b7db", foreground="#212529"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="pinktulip2",
    primary="#ff80c0", secondary="#6e3f63",
    success="#ff80c0", info="#ffffff",
    warning="#5c1a45", danger="#ff4fa7",
    light=dict(background="#f9c4df", foreground="#3a1230"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="minty",
    primary="#b98a44", secondary="#f3969a",
    success="#b98a44", info="#caa671",
    warning="#664d26", danger="#886633",
    light=dict(background="#b7e8e8", foreground="#3c3c3c"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="redrevolution",
    primary="#868686", secondary="#aaaaaa",
    success="#868686", info="#000000",
    warning="#ffffff", danger="#3f3f3f",
    light=dict(background="#a40004", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="superhero",
    primary="#4c9be8", secondary="#4e5d6c",
    success="#5bc0de", info="#5bc0de",
    warning="#ffffff", danger="#d9534f",
    dark=dict(background="#2b3e50", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="vapor",
    primary="#6e40c0", secondary="#ea38b8",
    success="#1da2f2", info="#ffffff",
    warning="#1da2f2", danger="#e34b54",
    dark=dict(background="#190831", foreground="#32fbe2"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="morph",
    primary="#378dfc", secondary="#aaaaaa",
    success="#5b62f4", info="#d50000",
    warning="#5b62f4", danger="#E52527",
    light=dict(background="#d9e3f1", foreground="#378dfc"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="cosmo",
    primary="#c6b700", secondary="#7E8081",
    success="#c6b700", info="#c6b700",
    warning="#ffffff", danger="#6246aa",
    light=dict(background="#02002f", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="pulse",
    primary="#593196", secondary="#69676E",
    success="#13b955", info="#009cdc",
    warning="#efa31d", danger="#fc3939",
    light=dict(background="#683e84", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="greengoblin",
    primary="#f39c12", secondary="#95a5a6",
    success="#f39c12", info="#f39c12",
    warning="#ffffff", danger="#6f7170",
    light=dict(background="#007512", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="darkly",
    primary="#375a7f", secondary="#444444",
    success="#375a7f", info="#2f2f2f",
    warning="#ffffff", danger="#e74c3c",
    dark=dict(background="#222222", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="blueterminal",
    primary="#c0c0c0", secondary="#ffff55",
    success="#55ff55", info="#ffff55",
    warning="#ffffff", danger="#ff5555",
    light=dict(background="#1d3c9c", foreground="#f2f2f2"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="bedrock",
    primary="#8d8d8d", secondary="#3a3a3a",
    success="#8d8d8d", info="#8d8d8d",
    warning="#ffffff", danger="#4d4d4d",
    light=dict(background="#6a6a6a", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="carrot",
    primary="#02b875", secondary="#3a3a3a",
    success="#02b875", info="#6d430a",
    warning="#ffffff", danger="#8e570d",
    light=dict(background="#ff7b3c", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="banana",
    primary="#8e570d", secondary="#8e570d",
    success="#8e570d", info="#ffffff",
    warning="#000000", danger="#000000",
    light=dict(background="#f4d000", foreground="#040404"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="lightsapphire",
    primary="#0080ff", secondary="#0080ff",
    success="#0080ff", info="#2b00d5",
    warning="#000000", danger="#2b00d5",
    light=dict(background="#ffffff", foreground="#040404"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="lightemerald",
    primary="#008000", secondary="#008000",
    success="#008000", info="#008000",
    warning="#000000", danger="#005b00",
    light=dict(background="#ffffff", foreground="#040404"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="darksapphire",
    primary="#0080ff", secondary="#0080ff",
    success="#0080ff", info="#0080ff",
    warning="#ffffff", danger="#2b00d5",
    light=dict(background="#222222", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="darkemerald",
    primary="#008000", secondary="#008000",
    success="#008000", info="#008000",
    warning="#ffffff", danger="#005b00",
    light=dict(background="#222222", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="bubs",
    primary="#e40061", secondary="#1079af",
    success="#1079af", info="#1079af",
    warning="#4a1840", danger="#c0133c",
    light=dict(background="#e4f4fd", foreground="#4a1840"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="flatly",
    primary="#2c3e50", secondary="#95a5a6",
    success="#2c3e50", info="#e2e2e2",
    warning="#000000", danger="#e74c3c",
    light=dict(background="#ffffff", foreground="#212529"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="cyborg",
    primary="#2a9fd6", secondary="#555555",
    success="#2a9fd6", info="#9933cc",
    warning="#2a9fd6", danger="#9933cc",
    dark=dict(background="#060606", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="solar",
    primary="#bc951a", secondary="#94a2a4",
    success="#3f98d7", info="#d95092",
    warning="#bc951a", danger="#d95092",
    dark=dict(background="#002B36", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="royalblue",
    primary="#a98e5c", secondary="#a98e5c",
    success="#a98e5c", info="#806a44",
    warning="#ffffff", danger="#806a44",
    dark=dict(background="#1c4b80", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="electricpurple",
    primary="#fff9eb", secondary="#444444",
    success="#fff9eb", info="#e74c3c",
    warning="#ffffff", danger="#ffefca",
    dark=dict(background="#6800ff", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="beige",
    primary="#3c280d", secondary="#343a40",
    success="#3c280d", info="#ae7046",
    warning="#000000", danger="#231709",
    light=dict(background="#fff8e7", foreground="#343a40"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="remix",
    primary="#8a00c4", secondary="#530077",
    success="#8a00c4", info="#000000",
    warning="#530077", danger="#530077",
    light=dict(background="#cfff04", foreground="#343a40"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="whiteonblack",
    primary="#ffffff", secondary="#eeeeee",
    success="#ffffff", info="#2f2f2f",
    warning="#ffffff", danger="#c8c8c8",
    dark=dict(background="#000000", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="blackonwhite",
    primary="#383838", secondary="#383838",
    success="#383838", info="#838383",
    warning="#000000", danger="#000000",
    light=dict(background="#ffffff", foreground="#212529"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="rebelwerks",
    primary="#363636", secondary="#f8f8f8",
    success="#363636", info="#ffe135",
    warning="#000000", danger="#020103",
    dark=dict(background="#cc9833", foreground="#000000"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="darkcyan",
    primary="#00c6c6", secondary="#00c6c6",
    success="#00c6c6", info="#ffffff",
    warning="#00cece", danger="#008080",
    dark=dict(background="#060606", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="windows95",
    primary="#000080", secondary="#4a4a4a",
    success="#007a00", info="#000080",
    warning="#000000", danger="#a00000",
    light=dict(background="#c0c0c0", foreground="#000000"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="expensetracker",
    primary="#00d500", secondary="#ff3c3c",
    success="#375a7f", info="#fe9677",
    warning="#ffffff", danger="#e74c3c",
    dark=dict(background="#41436a", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="expensetrackerlight",
    primary="#4582ec", secondary="#adb5bd",
    success="#02b875", info="#000000",
    warning="#f0ad4e", danger="#d9534f",
    light=dict(background="#ffffff", foreground="#343a40"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="expensetrackerdark",
    primary="#2a9fd6", secondary="#555555",
    success="#02b875", info="#ffffff",
    warning="#2a9fd6", danger="#d9534f",
    dark=dict(background="#060606", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="halloween",
    primary="#ea7500", secondary="#555555",
    success="#ea7500", info="#9933cc",
    warning="#ea7500", danger="#7a28a2",
    dark=dict(background="#151515", foreground="#9933cc"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="lightamethyst",
    primary="#8000ff", secondary="#21de25",
    success="#8000ff", info="#8000ff",
    warning="#400080", danger="#400080",
    light=dict(background="#ffffff", foreground="#343a40"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="darkamethyst",
    primary="#8000ff", secondary="#555555",
    success="#8000ff", info="#ab57ff",
    warning="#8000ff", danger="#400080",
    dark=dict(background="#161616", foreground="#ffffff"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="lightbee",
    primary="#f2f200", secondary="#383838",
    success="#f2f200", info="#bfbf00",
    warning="#000000", danger="#dfdf00",
    light=dict(background="#ffffff", foreground="#212529"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="christmas",
    primary="#008000", secondary="#aaaaaa",
    success="#008000", info="#f8b647",
    warning="#ffffff", danger="#005e00",
    light=dict(background="#a40004", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="koicha",
    primary="#95ca41", secondary="#95a5a6",
    success="#95ca41", info="#e2e2e2",
    warning="#f7e9d7", danger="#658a26",
    dark=dict(background="#3d1219", foreground="#f7e9d7"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="kiln",
    primary="#ac5835", secondary="#6f6259",
    success="#62804e", info="#c99a4b",
    warning="#d9a24f", danger="#b23758",
    dark=dict(background="#1b1714", foreground="#ece3d6"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="groove",
    primary="#1ed760", secondary="#b3b3b3",
    success="#1ed760", info="#b3b3b3",
    warning="#ffffff", danger="#f15e6c",
    light=dict(background="#121212", foreground="#ffffff"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="linen",
    primary="#4c618a", secondary="#676156",
    success="#4d6939", info="#8a5a2b",
    warning="#2b2a33", danger="#a6412a",
    light=dict(background="#f4efe6", foreground="#2b2a33"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="matcha",
    primary="#557136", secondary="#6d685d",
    success="#527231", info="#6b5a3e",
    warning="#2a2b24", danger="#c03631",
    light=dict(background="#f2efe4", foreground="#2a2b24"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="tangerinedusk",
    primary="#f64e01", secondary="#978777",
    success="#3f9a52", info="#8a5a3a",
    warning="#1d1a17", danger="#e45d55",
    light=dict(background="#fbf6ef", foreground="#1d1a17"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="nocturne",
    primary="#cda452", secondary="#b1a6b7",
    success="#97b371", info="#d7a6ae",
    warning="#efe6dc", danger="#eb9292",
    light=dict(background="#1a1420", foreground="#efe6dc"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="fjord",
    primary="#497656", secondary="#636d78",
    success="#497656", info="#abb4bc",
    warning="#e6e9ec", danger="#c13b48",
    dark=dict(background="#1c2024", foreground="#e6e9ec"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="velvet",
    primary="#b64461", secondary="#816472",
    success="#5d7341", info="#dea3ad",
    warning="#f3e6e0", danger="#b54b2a",
    dark=dict(background="#241318", foreground="#f3e6e0"),
    # light=dict(background=..., foreground=...),  # 1.x theme was dark-only
).register()

ExactTheme(
    name="phthalo",
    primary="#123f31", secondary="#5e6861",
    success="#2b7248", info="#396a8a",
    warning="#1d2420", danger="#ab4423",
    light=dict(background="#f1efea", foreground="#1d2420"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="sundown",
    primary="#a83e2b", secondary="#6b5b77",
    success="#5a6627", info="#925031",
    warning="#2d2233", danger="#b7293e",
    light=dict(background="#efe6f2", foreground="#2d2233"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="butter",
    primary="#5a3a24", secondary="#6d6049",
    success="#456b33", info="#85572a",
    warning="#2e2117", danger="#b62b3c",
    light=dict(background="#f7efc9", foreground="#2e2117"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="persimmon",
    primary="#f38452", secondary="#b199c7",
    success="#98ab31", info="#dc8e75",
    warning="#f4e9e1", danger="#ff7777",
    light=dict(background="#1f1424", foreground="#f4e9e1"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="chartreuse",
    primary="#aed119", secondary="#c9bdea",
    success="#aed119", info="#dec267",
    warning="#eef2e4", danger="#ff8a7a",
    light=dict(background="#151a12", foreground="#eef2e4"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="templeos",
    primary="#0000aa", secondary="#aa00aa",
    success="#00aa00", info="#00aaaa",
    warning="#0000aa", danger="#aa0000",
    light=dict(background="#ffffff", foreground="#0000aa"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="lotion",
    primary="#16404d", secondary="#56767f",
    success="#2e6b57", info="#2f6474",
    warning="#16404d", danger="#9b3b36",
    light=dict(background="#fafafa", foreground="#16404d"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

ExactTheme(
    name="japaneseindigo",
    primary="#fafafa", secondary="#a9c6ce",
    success="#b8dcc6", info="#cfe3e8",
    warning="#fafafa", danger="#f4a69e",
    light=dict(background="#16404d", foreground="#fafafa"),
    # dark=dict(background=..., foreground=...),  # 1.x theme was light-only
).register()

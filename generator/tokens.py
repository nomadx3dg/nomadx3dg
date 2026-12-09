"""Design tokens: every colour, typeface and size used by the generated graphics."""

W = 830          # width of every full-width graphic (GitHub's README column is ~880px)
PAD = 32         # inner padding of panels

C = {
    "bg": "#07060d",       # page, deep near-black with a violet cast
    "panel": "#0b0a15",    # panel fill
    "raised": "#14112a",   # buttons, plates
    "line": "#2a2350",     # borders
    "soft": "#171330",     # hairlines inside panels
    "ink": "#f6f3ff",      # bright type
    "text": "#cfc9e8",     # body copy
    "muted": "#9d96bd",    # secondary text
    "dim": "#625c88",      # tertiary text
    "accent": "#9d6bff",   # primary: expressive violet
    "accent2": "#c9b0ff",  # light violet
    "blue": "#3fb8ff",     # complementary: electric blue
}

# Graphics render inside <img>, so only system fonts are available.
FONTS = {
    "serif": "Georgia,'Iowan Old Style','Palatino Linotype','Noto Serif','DejaVu Serif',serif",
    "sans": "system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif",
    "mono": "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono','DejaVu Sans Mono',monospace",
}
# Average advance width in em, used to wrap text without a font engine (a little generous).
ADV = {"serif": 0.52, "sans": 0.54, "mono": 0.61}

# Contribution "stars": quiet -> bright
HEAT = ["#2b2455", "#6b4bd6", "#9d6bff", "#c9b0ff", "#3fb8ff"]
